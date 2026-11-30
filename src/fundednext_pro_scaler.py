"""
FundedNext Stellar 2-Step Simulation Engine with FundedNext Pro Scale-Up Program
Compliant with official FundedNext policies effective January 12, 2026.
"""
import pandas as pd
import numpy as np

class FundedNextProScaler:
    def __init__(
        self,
        nas_eval_risk=0.0100,
        nas_funded_tiers=(0.0060, 0.0035, 0.0015),
        gold_eval_risk=0.0150,
        gold_funded_tiers=(0.0100, 0.0060, 0.0030),
        num_accounts=3,
        initial_balance=200000.0,
        challenge_fee=1099.99,
        first_payout_bonus=3900.0,
        min_growth_pct=0.04,
        scale_boost=1.25,
        max_capital_ceiling=4000000.0
    ):
        self.nas_eval_risk = nas_eval_risk
        self.nas_funded_tiers = nas_funded_tiers
        self.gold_eval_risk = gold_eval_risk
        self.gold_funded_tiers = gold_funded_tiers
        self.num_accounts = num_accounts
        self.initial_balance = initial_balance
        self.challenge_fee = challenge_fee
        self.first_payout_bonus = first_payout_bonus
        self.min_growth_pct = min_growth_pct
        self.scale_boost = scale_boost
        self.max_capital_ceiling = max_capital_ceiling

    def run_simulation(self, df_trades: pd.DataFrame, wait_for_4pct=True, enable_scaling=True):
        accounts = []
        for i in range(self.num_accounts):
            accounts.append({
                'id': i + 1,
                'state': 'P1',
                'base_size': self.initial_balance,
                'eq': self.initial_balance,
                'peak': self.initial_balance,
                'cycle_start_eq': self.initial_balance,
                'funded_start_dt': None,
                'last_payout_dt': None,
                'first_payout_done': False,
                'is_pro': False,
                'pro_bonus_paid': False,
                'split': 0.80,
                'qualifying_cycles': 0,
                'scale_level': 0,
                'scale_history': []
            })

        trade_logs = []
        events = []

        for idx, row in df_trades.iterrows():
            dt = row['exit_dt']
            r_m = row['r_mult']
            asset = row['asset']

            trade_spent = 0.0
            trade_payout = 0.0

            for acct in accounts:
                if acct['state'] == 'BLOWN':
                    trade_spent += self.challenge_fee
                    acct['state'] = 'P1'
                    acct['base_size'] = self.initial_balance
                    acct['eq'] = self.initial_balance
                    acct['peak'] = self.initial_balance
                    acct['cycle_start_eq'] = self.initial_balance
                    acct['funded_start_dt'] = None
                    acct['last_payout_dt'] = None
                    acct['first_payout_done'] = False
                    acct['is_pro'] = False
                    acct['pro_bonus_paid'] = False
                    acct['split'] = 0.80
                    acct['qualifying_cycles'] = 0
                    acct['scale_level'] = 0
                    events.append({'dt': dt, 'acct': acct['id'], 'type': 'REBUY', 'amount': self.challenge_fee})

                base = acct['base_size']

                if acct['state'] in ['P1', 'P2']:
                    risk = self.gold_eval_risk if asset == 'GOLD' else self.nas_eval_risk
                else: # FUNDED
                    dd_pct = (acct['peak'] - acct['eq']) / base * 100.0
                    t_norm, t_mid, t_deep = self.gold_funded_tiers if asset == 'GOLD' else self.nas_funded_tiers
                    if dd_pct < 3.0:
                        risk = t_norm
                    elif dd_pct < 6.0:
                        risk = t_mid
                    else:
                        risk = t_deep

                pnl = acct['eq'] * risk * r_m
                acct['eq'] += pnl
                if acct['eq'] > acct['peak']:
                    acct['peak'] = acct['eq']

                # Phase transitions
                if acct['state'] == 'P1':
                    if acct['eq'] <= base * 0.90:
                        acct['state'] = 'BLOWN'
                        events.append({'dt': dt, 'acct': acct['id'], 'type': 'BLOWN_P1'})
                    elif acct['eq'] >= base * 1.08:
                        acct['state'] = 'P2'
                        acct['eq'] = base
                        acct['peak'] = base
                elif acct['state'] == 'P2':
                    if acct['eq'] <= base * 0.90:
                        acct['state'] = 'BLOWN'
                        events.append({'dt': dt, 'acct': acct['id'], 'type': 'BLOWN_P2'})
                    elif acct['eq'] >= base * 1.05:
                        acct['state'] = 'FUNDED'
                        acct['eq'] = base
                        acct['peak'] = base
                        acct['cycle_start_eq'] = base
                        acct['funded_start_dt'] = dt
                        acct['last_payout_dt'] = dt
                        events.append({'dt': dt, 'acct': acct['id'], 'type': 'PASSED_FUNDED', 'base': base})
                elif acct['state'] == 'FUNDED':
                    floor = base * 0.90
                    if acct['eq'] <= floor:
                        acct['state'] = 'BLOWN'
                        events.append({'dt': dt, 'acct': acct['id'], 'type': 'BLOWN_FUNDED', 'eq': acct['eq'], 'base': base})
                    else:
                        days_since_payout = (dt - acct['last_payout_dt']).days if acct['last_payout_dt'] else 30
                        min_req_days = 21 if not acct['first_payout_done'] else 14
                        profit_above_base = acct['eq'] - base
                        cycle_growth = (acct['eq'] - acct['cycle_start_eq']) / base
                        threshold = base * self.min_growth_pct if wait_for_4pct else 5000.0

                        if days_since_payout >= min_req_days and profit_above_base >= threshold:
                            buffer_amt = base * 0.02
                            withdrawable = profit_above_base - buffer_amt

                            if withdrawable > 0:
                                is_qualifying = cycle_growth >= self.min_growth_pct
                                trader_share = withdrawable * acct['split']
                                bonus = 0.0

                                if not acct['first_payout_done']:
                                    bonus += self.challenge_fee
                                    acct['first_payout_done'] = True

                                payout_amount = trader_share + bonus
                                trade_payout += payout_amount

                                acct['eq'] -= withdrawable
                                acct['peak'] = acct['eq']
                                acct['cycle_start_eq'] = acct['eq']
                                acct['last_payout_dt'] = dt

                                events.append({
                                    'dt': dt,
                                    'acct': acct['id'],
                                    'type': 'PAYOUT',
                                    'amount': payout_amount,
                                    'withdrawable': withdrawable,
                                    'growth_pct': cycle_growth * 100.0,
                                    'is_qualifying': is_qualifying,
                                    'base': base
                                })

                                if enable_scaling and is_qualifying:
                                    acct['qualifying_cycles'] += 1
                                    days_active = (dt - acct['funded_start_dt']).days if acct['funded_start_dt'] else 0

                                    if acct['qualifying_cycles'] >= 4 and days_active >= 60:
                                        old_base = acct['base_size']
                                        new_base = min(old_base * self.scale_boost, self.max_capital_ceiling)
                                        acct['base_size'] = new_base
                                        acct['scale_level'] += 1
                                        acct['is_pro'] = True
                                        acct['split'] = 0.90

                                        if not acct['pro_bonus_paid']:
                                            trade_payout += self.first_payout_bonus
                                            acct['pro_bonus_paid'] = True
                                            events.append({
                                                'dt': dt, 'acct': acct['id'], 'type': 'PRO_BONUS', 'amount': self.first_payout_bonus
                                            })

                                        acct['eq'] = new_base + (acct['eq'] - old_base)
                                        acct['peak'] = acct['eq']
                                        acct['cycle_start_eq'] = acct['eq']
                                        acct['qualifying_cycles'] = 0

                                        events.append({
                                            'dt': dt,
                                            'acct': acct['id'],
                                            'type': 'SCALE_UP',
                                            'old_base': old_base,
                                            'new_base': new_base,
                                            'level': acct['scale_level']
                                        })

            funded_accts = [a for a in accounts if a['state'] == 'FUNDED']
            total_funded_cap = sum([a['base_size'] for a in funded_accts]) if funded_accts else 0.0

            trade_logs.append({
                'dt': dt,
                'spent': trade_spent,
                'payout': trade_payout,
                'funded_count': len(funded_accts),
                'total_funded_cap': total_funded_cap
            })

        df_tl = pd.DataFrame(trade_logs)
        df_tl['year_month'] = df_tl['dt'].dt.strftime('%Y-%m')
        initial_spend = self.num_accounts * self.challenge_fee

        all_months = pd.date_range(df_trades['entry_dt'].min(), df_trades['exit_dt'].max(), freq='MS').strftime('%Y-%m').tolist()
        monthly_data = []
        cum_cash = -initial_spend

        for ym in all_months:
            m_tl = df_tl[df_tl['year_month'] == ym]
            m_payouts = m_tl['payout'].sum() if len(m_tl) > 0 else 0.0
            m_spent = m_tl['spent'].sum() if len(m_tl) > 0 else 0.0
            if ym == all_months[0]:
                m_spent += initial_spend
            cum_cash += (m_payouts - (m_tl['spent'].sum() if len(m_tl) > 0 else 0.0))
            cap = m_tl['total_funded_cap'].max() if len(m_tl) > 0 else 0.0

            monthly_data.append({
                'Month': ym,
                'Payouts': m_payouts,
                'Spent': m_spent,
                'Net_Cash': m_payouts - m_spent,
                'Cum_Cash': cum_cash,
                'Funded_Capital': cap
            })

        df_m = pd.DataFrame(monthly_data)
        df_m['Year'] = df_m['Month'].apply(lambda x: x[:4])

        yearly_summary = df_m.groupby('Year').agg({
            'Payouts': 'sum',
            'Spent': 'sum',
            'Net_Cash': 'sum',
            'Funded_Capital': 'max'
        })
        payout_counts = df_m[df_m['Payouts'] > 0].groupby('Year')['Payouts'].count()
        yearly_summary['Payout_Months'] = payout_counts.reindex(yearly_summary.index, fill_value=0).astype(int)
        zero_counts = df_m[df_m['Payouts'] == 0].groupby('Year')['Payouts'].count()
        yearly_summary['Zero_Months'] = zero_counts.reindex(yearly_summary.index, fill_value=0).astype(int)

        df_ev = pd.DataFrame(events)
        return df_m, yearly_summary, df_ev, accounts
