import os, sys
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

base_dir = r'C:\Users\kingcuber\.gemini\antigravity\brain\60e3a597-47c2-40ce-b2b7-8a790e4fadde'
scratch_dir = os.path.join(base_dir, 'scratch')
data_path = os.path.join(scratch_dir, 'portfolio_nas_gold_trades_2015_2026.parquet')
rolling_path = os.path.join(scratch_dir, 'rolling_eval_daily_results.parquet')
artifact_path = os.path.join(base_dir, 'portfolio_monte_carlo_and_rolling_evals.png')

df_trades = pd.read_parquet(data_path).sort_values('exit_dt').reset_index(drop=True)
df_rolling = pd.read_parquet(rolling_path)

print(f"Loaded {len(df_trades)} historical trades.")

# Extract trade arrays for fast numpy sampling
# For each trade: (asset, r_mult)
# We map asset to its risk:
# Evaluation: NASDAQ = 1.0%, GOLD = 1.5%
eval_returns = np.where(df_trades['asset'] == 'GOLD', df_trades['r_mult'] * 0.015, df_trades['r_mult'] * 0.010)

print(f"Evaluation Trades Pool: Mean return = {eval_returns.mean()*100:.3f}% | Win Rate = {(eval_returns>0).mean()*100:.1f}%")

np.random.seed(42)
N_SIMS = 10000
MAX_TRADES = 250 # max trades before timing out an eval

print(f"\n--- RUNNING 10,000 MONTE CARLO EVALUATION SIMULATIONS ---")
mc_eval_results = []
mc_equity_paths = []

for sim_i in range(N_SIMS):
    # Phase 1: Target +8%, Floor -10%
    p1_eq = 1.0
    p1_passed = False
    p1_blown = False
    p1_trades = 0
    
    # Store path for first 100 sims for plotting
    store_path = (sim_i < 100)
    path = [p1_eq] if store_path else None
    
    # Sample random trades with replacement
    sampled_idx = np.random.randint(0, len(eval_returns), size=MAX_TRADES)
    sampled_rets = eval_returns[sampled_idx]
    
    for r in sampled_rets:
        p1_eq += r
        p1_trades += 1
        if store_path: path.append(p1_eq)
        if p1_eq >= 1.08:
            p1_passed = True
            break
        elif p1_eq <= 0.90:
            p1_blown = True
            break
            
    if p1_blown or not p1_passed:
        mc_eval_results.append({
            'sim': sim_i,
            'status': 'BLOWN_P1' if p1_blown else 'TIMEOUT_P1',
            'p1_passed': False,
            'p2_passed': False,
            'p1_trades': p1_trades,
            'p2_trades': 0,
            'total_trades': p1_trades
        })
        if store_path:
            mc_equity_paths.append({'path': path, 'status': 'BLOWN'})
        continue
        
    # Phase 2: Target +5%, Floor -10%
    p2_eq = 1.0
    p2_passed = False
    p2_blown = False
    p2_trades = 0
    
    sampled_idx2 = np.random.randint(0, len(eval_returns), size=MAX_TRADES)
    sampled_rets2 = eval_returns[sampled_idx2]
    
    for r in sampled_rets2:
        p2_eq += r
        p2_trades += 1
        if store_path: path.append(1.08 + (p2_eq - 1.0)) # visual continuation
        if p2_eq >= 1.05:
            p2_passed = True
            break
        elif p2_eq <= 0.90:
            p2_blown = True
            break
            
    status = 'PASSED_FUNDED' if p2_passed else ('BLOWN_P2' if p2_blown else 'TIMEOUT_P2')
    mc_eval_results.append({
        'sim': sim_i,
        'status': status,
        'p1_passed': True,
        'p2_passed': p2_passed,
        'p1_trades': p1_trades,
        'p2_trades': p2_trades,
        'total_trades': p1_trades + p2_trades
    })
    if store_path:
        mc_equity_paths.append({'path': path, 'status': 'PASSED' if p2_passed else 'BLOWN'})

df_mc_eval = pd.DataFrame(mc_eval_results)

mc_passed = df_mc_eval[df_mc_eval['status'] == 'PASSED_FUNDED']
mc_p1_passed = df_mc_eval['p1_passed'].sum()

print("\n--- MONTE CARLO EVALUATION STATS (10,000 SIMULATIONS) ---")
print(f"Monte Carlo Phase 1 Pass Rate: {mc_p1_passed / N_SIMS * 100:.2f}%")
print(f"Monte Carlo Full Funded Pass Rate: {len(mc_passed) / N_SIMS * 100:.2f}%")
print(f"Monte Carlo Blown Phase 1: {(df_mc_eval['status']=='BLOWN_P1').sum() / N_SIMS * 100:.2f}%")
print(f"Monte Carlo Blown Phase 2: {(df_mc_eval['status']=='BLOWN_P2').sum() / N_SIMS * 100:.2f}%")
print(f"Monte Carlo Timeout / Unresolved: {(df_mc_eval['status'].str.startswith('TIMEOUT')).sum() / N_SIMS * 100:.2f}%")

print("\nTrades to Pass (Monte Carlo Passed Paths):")
print(f"Phase 1 Trades: Mean = {mc_passed['p1_trades'].mean():.1f} | Median = {mc_passed['p1_trades'].median():.1f}")
print(f"Phase 2 Trades: Mean = {mc_passed['p2_trades'].mean():.1f} | Median = {mc_passed['p2_trades'].median():.1f}")
print(f"Total Trades to Funded: Mean = {mc_passed['total_trades'].mean():.1f} | Median = {mc_passed['total_trades'].median():.1f}")
for p in [10, 25, 50, 75, 90, 95]:
    print(f"  {p}th Percentile Trades: {np.percentile(mc_passed['total_trades'], p):.1f}")

# Part 2: Monte Carlo Simulation of Funded Account Survival (Stepped Risk)
# Simulate 1 year of funded trading (approx 135 trades = NASDAQ ~115 + Gold ~20)
print(f"\n--- RUNNING 10,000 MONTE CARLO FUNDED ACCOUNT SURVIVAL SIMULATIONS (135 TRADES) ---")
TRADES_PER_YEAR = 135
mc_funded_results = []

trade_assets = df_trades['asset'].values
trade_r_mults = df_trades['r_mult'].values
n_pool = len(df_trades)

for sim_i in range(N_SIMS):
    eq = 200000.0
    peak = 200000.0
    max_dd = 0.0
    blown = False
    payouts = 0.0
    
    # Sample 135 trades
    sample_indices = np.random.randint(0, n_pool, size=TRADES_PER_YEAR)
    
    for s_idx in sample_indices:
        asset = trade_assets[s_idx]
        r_m = trade_r_mults[s_idx]
        
        dd_pct = (peak - eq) / 200000.0 * 100.0
        if asset == 'GOLD':
            risk = 0.0100 if dd_pct < 3.0 else (0.0060 if dd_pct < 6.0 else 0.0030)
        else:
            risk = 0.0060 if dd_pct < 3.0 else (0.0035 if dd_pct < 6.0 else 0.0015)
            
        pnl = eq * risk * r_m
        eq += pnl
        if eq > peak:
            peak = eq
        
        curr_dd = peak - eq
        if curr_dd > max_dd:
            max_dd = curr_dd
            
        if eq <= 180000.0: # 10% breach
            blown = True
            break
            
    mc_funded_results.append({
        'sim': sim_i,
        'blown': blown,
        'max_dd': max_dd,
        'max_dd_pct': max_dd / 200000.0 * 100.0,
        'final_eq': eq,
        'annual_profit': eq - 200000.0
    })

df_mc_funded = pd.DataFrame(mc_funded_results)
blown_funded_count = df_mc_funded['blown'].sum()
print(f"Funded Account Ruin Rate (1 Year): {blown_funded_count / N_SIMS * 100:.2f}% ({blown_funded_count}/{N_SIMS})")
print(f"Survival Rate: {(1 - blown_funded_count / N_SIMS) * 100:.2f}%")
print(f"Max Drawdown (Funded): Median = ${df_mc_funded['max_dd'].median():,.2f} ({df_mc_funded['max_dd_pct'].median():.1f}%)")
print(f"95th Percentile Max Drawdown = ${np.percentile(df_mc_funded['max_dd'], 95):,.2f} ({np.percentile(df_mc_funded['max_dd_pct'], 95):.1f}%)")
print(f"99th Percentile Max Drawdown = ${np.percentile(df_mc_funded['max_dd'], 99):,.2f} ({np.percentile(df_mc_funded['max_dd_pct'], 99):.1f}%)")

# PART 3: GENERATE HIGH RESOLUTION VISUAL ARTIFACT
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
plt.subplots_adjust(hspace=0.35, wspace=0.25)

# Panel 1: Rolling Daily Evaluations - Time to Funded Distribution (3,006 Evals)
passed_rolling = df_rolling[df_rolling['status'] == 'PASSED_FUNDED']
axes[0, 0].hist(passed_rolling['total_days'], bins=40, color='#2196F3', edgecolor='black', alpha=0.75, density=False)
axes[0, 0].axvline(passed_rolling['total_days'].median(), color='#E91E63', lw=2.5, ls='--', label=f"Median: {passed_rolling['total_days'].median():.0f} days (~{passed_rolling['total_days'].median()/30:.1f} mos)")
axes[0, 0].axvline(passed_rolling['total_days'].mean(), color='#FF9800', lw=2.0, ls=':', label=f"Mean: {passed_rolling['total_days'].mean():.0f} days (~{passed_rolling['total_days'].mean()/30:.1f} mos)")
axes[0, 0].set_title(f"1. Rolling Evaluation Time to Pass (3,006 Daily Challenges)\nHistorical Funded Pass Rate: {len(passed_rolling)/len(df_rolling)*100:.1f}%", fontsize=11, fontweight='bold')
axes[0, 0].set_xlabel("Calendar Days from Challenge Start to Funded", fontsize=10, fontweight='bold')
axes[0, 0].set_ylabel("Number of Passing Accounts", fontsize=10, fontweight='bold')
axes[0, 0].grid(True, alpha=0.3)
axes[0, 0].legend(loc='upper right', frameon=True, fontsize=9)

# Panel 2: Monte Carlo 10,000 Bootstrap - Trades to Pass CDF / Histogram
axes[0, 1].hist(mc_passed['total_trades'], bins=35, color='#4CAF50', edgecolor='black', alpha=0.75)
axes[0, 1].axvline(mc_passed['total_trades'].median(), color='#D32F2F', lw=2.5, ls='--', label=f"Median: {mc_passed['total_trades'].median():.0f} trades")
axes[0, 1].axvline(mc_passed['total_trades'].mean(), color='#FF9800', lw=2.0, ls=':', label=f"Mean: {mc_passed['total_trades'].mean():.1f} trades")
axes[0, 1].set_title(f"2. Monte Carlo Trades to Funded (10,000 Bootstrap Sims)\nMC Simulated Pass Rate: {len(mc_passed)/N_SIMS*100:.1f}%", fontsize=11, fontweight='bold')
axes[0, 1].set_xlabel("Total Executed Trades (Phase 1 + Phase 2)", fontsize=10, fontweight='bold')
axes[0, 1].set_ylabel("Simulations Count", fontsize=10, fontweight='bold')
axes[0, 1].grid(True, alpha=0.3)
axes[0, 1].legend(loc='upper right', frameon=True, fontsize=9)

# Panel 3: Monte Carlo Equity Paths Fan Chart (100 Sampled Runs)
for item in mc_equity_paths:
    col = '#00C805' if item['status'] == 'PASSED' else '#F44336'
    alp = 0.35 if item['status'] == 'PASSED' else 0.25
    axes[1, 0].plot(item['path'], color=col, alpha=alp, lw=1.0)
axes[1, 0].axhline(1.08, color='green', lw=2.0, ls='--', label='Phase 1 Target (+8%)')
axes[1, 0].axhline(1.13, color='#00E676', lw=2.5, ls='-', label='Phase 2 Target (+13% Cumulative)')
axes[1, 0].axhline(0.90, color='red', lw=2.5, ls='--', label='FundedNext Max Loss Floor (-10%)')
axes[1, 0].axhline(1.00, color='gray', lw=1.0, ls=':')
axes[1, 0].set_title("3. Monte Carlo Evaluation Equity Curves (100 Sampled Runs)", fontsize=11, fontweight='bold')
axes[1, 0].set_xlabel("Trade Number", fontsize=10, fontweight='bold')
axes[1, 0].set_ylabel("Account Equity Multiple", fontsize=10, fontweight='bold')
axes[1, 0].set_ylim(0.85, 1.25)
axes[1, 0].grid(True, alpha=0.3)
axes[1, 0].legend(loc='upper left', frameon=True, fontsize=9)

# Panel 4: Monte Carlo Funded Account Maximum Drawdown Distribution (10,000 Runs)
axes[1, 1].hist(df_mc_funded['max_dd_pct'], bins=40, color='#9C27B0', edgecolor='black', alpha=0.75)
axes[1, 1].axvline(10.0, color='red', lw=3.0, ls='--', label='10% Static Kill Floor')
axes[1, 1].axvline(df_mc_funded['max_dd_pct'].median(), color='#FFD54F', lw=2.5, ls='-', label=f"Median DD: {df_mc_funded['max_dd_pct'].median():.1f}% (${df_mc_funded['max_dd'].median():,.0f})")
axes[1, 1].axvline(np.percentile(df_mc_funded['max_dd_pct'], 95), color='#FF9800', lw=2.0, ls=':', label=f"95% Worst DD: {np.percentile(df_mc_funded['max_dd_pct'], 95):.1f}%")
axes[1, 1].set_title(f"4. Funded Account 1-Year Max Drawdown Distribution\n1-Year Capital Survival Rate: {(1-blown_funded_count/N_SIMS)*100:.2f}%", fontsize=11, fontweight='bold')
axes[1, 1].set_xlabel("Maximum Drawdown Percentage (%)", fontsize=10, fontweight='bold')
axes[1, 1].set_ylabel("Simulations Count", fontsize=10, fontweight='bold')
axes[1, 1].grid(True, alpha=0.3)
axes[1, 1].legend(loc='upper right', frameon=True, fontsize=9)

plt.tight_layout()
plt.savefig(artifact_path, dpi=300)
plt.close()
print(f"\nArtifact successfully saved to {artifact_path}")
