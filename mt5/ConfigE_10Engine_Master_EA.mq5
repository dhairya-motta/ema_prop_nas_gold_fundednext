//+------------------------------------------------------------------+
//|                               ConfigE_10Engine_Master_EA.mq5     |
//|   10-Engine Multi-Asset Trend, Manipulation & Mean-Reversion     |
//| XAU(D1+H1+H1MR) | USTEC(M15+H4MR) | DE40(M15) | US500(H4+H4MR) | JP225(M30) | EURUSD(H1) |
//+------------------------------------------------------------------+
#property copyright "Dhairya Motta — Config E 10-Engine Portfolio"
#property version   "4.00"
#property strict

#include <Trade\Trade.mqh>
#include <Trade\PositionInfo.mqh>
#include <Trade\OrderInfo.mqh>

enum ENUM_PORTFOLIO_MODE
{
   MODE_PERSONAL_1X      = 0, // Personal 1.0x Base (Compounding | 0.35% GM / 0.15% EMAs & MR)
   MODE_PERSONAL_15X     = 1, // Personal 1.5x Mild (Compounding | 0.525% GM / 0.225% EMAs & MR)
   MODE_PROP_V2B_P1      = 2, // Prop V2b-FloatSafe Phase 1 (2.25x Fixed | 0.788% GM / 0.338% Others)
   MODE_PROP_V2B_P2      = 3, // Prop V2b-FloatSafe Phase 2 (2.00x Fixed | 0.700% GM / 0.300% Others)
   MODE_PROP_V2B_FUNDED  = 4, // Prop V2b-FloatSafe Funded (1.50x Fixed | 0.525% GM / 0.225% Others)
   MODE_CUSTOM           = 5  // Custom Multiplier & Capital Mode
};

input group "=== PORTFOLIO RISK SETTINGS ==="
input ENUM_PORTFOLIO_MODE InpMode             = MODE_PROP_V2B_P1; // Portfolio Risk Preset
input double              InpCustomMult       = 1.00;             // Custom Risk Multiplier (MODE_CUSTOM only)
input bool                InpCustomFixedCap   = true;             // Use Fixed Reference Capital? (MODE_CUSTOM only)
input double              InpPropRefCapital   = 100000.0;         // Prop Reference Capital (Account Ccy)
input bool                InpUseDailyLossGuard= true;             // Enable Daily Loss Guard (Prop Safety)
input double              InpDailyMaxLossUsd  = 4500.0;           // Max Daily Floating Drop Before Flatten ($)
input bool                InpDrawDashboard    = true;             // Show Live Chart Status Comment

input group "=== BROKER SYMBOL NAMES (Auto-Aliases Supported) ==="
input string InpSymGold = "XAUUSD"; // Gold Symbol (XAUUSD)
input string InpSymNQ   = "USTEC";  // Nasdaq 100 Symbol (USTEC / NAS100)
input string InpSymDAX  = "DE40";   // Germany 40 Symbol (DE40 / GER40)
input string InpSymSPX  = "US500";  // S&P 500 Symbol (US500 / SPX500)
input string InpSymJPX  = "JP225";  // Nikkei 225 Symbol (JP225 / JPN225 / NI225)
input string InpSymEUR  = "EURUSD"; // EUR/USD Symbol (EURUSD)

input group "=== ENGINE TOGGLES & MAGIC NUMBERS ==="
input bool InpEnable_GM     = true; // Enable E1: Gold Daily Manipulation (D1/72h)
input bool InpEnable_NQ     = true; // Enable E2: NQ 15m EMA 60/180 10RR LongOnly
input bool InpEnable_G1H    = true; // Enable E3: Gold 1H EMA 5/35 4RR LongOnly
input bool InpEnable_DAX    = true; // Enable E4: DAX 15m EMA 25/40 8RR BothDirs
input bool InpEnable_SPX    = true; // Enable E5: SPX 4h EMA 25/50 6RR LongOnly
input bool InpEnable_JPX    = true; // Enable E6: JPX 30m EMA 5/15 10RR LongOnly
input bool InpEnable_EUR    = true; // Enable E7: EURUSD 1h EMA 30/50 4RR BothDirs
input bool InpEnable_NQ_MR  = true; // Enable E8: NQ 4h BB(25,2.5)+ADX<25 3RR BothDirs
input bool InpEnable_XAU_MR = true; // Enable E9: Gold 1H BB(30,1.75)+SMA200 Snap 3RR BothDirs
input bool InpEnable_SPX_MR = true; // Enable E10: SPX 4H BB(30,2.50) Snap 2RR BothDirs

#define MAGIC_GM      61001
#define MAGIC_NQ      61002
#define MAGIC_G1H     61003
#define MAGIC_DAX     61004
#define MAGIC_SPX     61005
#define MAGIC_JPX     61006
#define MAGIC_EUR     61007
#define MAGIC_NQ_MR   61008
#define MAGIC_XAU_MR  61009
#define MAGIC_SPX_MR  61010

CTrade        g_trade;
CPositionInfo g_pos;
COrderInfo    g_ord;

// Resolved broker symbols
string g_symGold = "";
string g_symNQ   = "";
string g_symDAX  = "";
string g_symSPX  = "";
string g_symJPX  = "";
string g_symEUR  = "";

// Indicator handles
int g_hGM_Ema20    = INVALID_HANDLE, g_hGM_Ema50    = INVALID_HANDLE;
int g_hNQ_EmaF     = INVALID_HANDLE, g_hNQ_EmaS     = INVALID_HANDLE, g_hNQ_Atr    = INVALID_HANDLE;
int g_hG1H_EmaF    = INVALID_HANDLE, g_hG1H_EmaS    = INVALID_HANDLE;
int g_hDAX_EmaF    = INVALID_HANDLE, g_hDAX_EmaS    = INVALID_HANDLE, g_hDAX_Atr   = INVALID_HANDLE;
int g_hSPX_EmaF    = INVALID_HANDLE, g_hSPX_EmaS    = INVALID_HANDLE, g_hSPX_Atr   = INVALID_HANDLE;
int g_hJPX_EmaF    = INVALID_HANDLE, g_hJPX_EmaS    = INVALID_HANDLE, g_hJPX_Atr   = INVALID_HANDLE;
int g_hEUR_EmaF    = INVALID_HANDLE, g_hEUR_EmaS    = INVALID_HANDLE, g_hEUR_Atr   = INVALID_HANDLE;
int g_hNQMR_Bands  = INVALID_HANDLE, g_hNQMR_Adx    = INVALID_HANDLE, g_hNQMR_Atr  = INVALID_HANDLE;
int g_hXAUMR_Bands = INVALID_HANDLE, g_hXAUMR_Sma200= INVALID_HANDLE, g_hXAUMR_Atr = INVALID_HANDLE;
int g_hSPXMR_Bands = INVALID_HANDLE, g_hSPXMR_Atr   = INVALID_HANDLE;

// Last processed bar timestamps
datetime g_lastBar_GM     = 0;
datetime g_lastBar_NQ     = 0;
datetime g_lastBar_G1H    = 0;
datetime g_lastBar_DAX    = 0;
datetime g_lastBar_SPX    = 0;
datetime g_lastBar_JPX    = 0;
datetime g_lastBar_EUR    = 0;
datetime g_lastBar_NQ_MR  = 0;
datetime g_lastBar_XAU_MR = 0;
datetime g_lastBar_SPX_MR = 0;

// Daily floating drawdown tracker
int    g_guardDayYMD     = -1;
double g_dayStartEquity  = 0.0;
bool   g_haltedToday     = false;

//+------------------------------------------------------------------+
//| Helper: Resolve Broker Symbol With Fallback Aliases               |
//+------------------------------------------------------------------+
string ResolveSymbol(const string primary, const string a1, const string a2, const string a3, const string a4)
{
   string candidates[5];
   candidates[0] = primary;
   candidates[1] = a1;
   candidates[2] = a2;
   candidates[3] = a3;
   candidates[4] = a4;
   for(int i = 0; i < 5; i++)
   {
      if(candidates[i] == "") continue;
      if(SymbolSelect(candidates[i], true))
         return candidates[i];
      int total = SymbolsTotal(false);
      for(int s = 0; s < total; s++)
      {
         string nm = SymbolName(s, false);
         if(StringFind(nm, candidates[i]) == 0 && SymbolSelect(nm, true))
            return nm;
      }
   }
   return "";
}

//+------------------------------------------------------------------+
//| Helper: Get Active Risk Multiplier & Reference Capital           |
//+------------------------------------------------------------------+
double GetActiveMultiplier()
{
   switch(InpMode)
   {
      case MODE_PERSONAL_1X:     return 1.00;
      case MODE_PERSONAL_15X:    return 1.50;
      case MODE_PROP_V2B_P1:     return 2.25;
      case MODE_PROP_V2B_P2:     return 2.00;
      case MODE_PROP_V2B_FUNDED: return 1.50;
      default:                   return InpCustomMult;
   }
}

bool IsFixedCapitalMode()
{
   if(InpMode == MODE_PERSONAL_1X || InpMode == MODE_PERSONAL_15X) return false;
   if(InpMode == MODE_CUSTOM) return InpCustomFixedCap;
   return true;
}

double GetRiskDollars(double baseWeight)
{
   double cap = IsFixedCapitalMode() ? InpPropRefCapital : AccountInfoDouble(ACCOUNT_BALANCE);
   return cap * baseWeight * GetActiveMultiplier();
}

//+------------------------------------------------------------------+
//| Helper: Exact Multi-Currency Risk-Based Lot Sizing               |
//+------------------------------------------------------------------+
double CalcLotsByRisk(const string sym, ENUM_ORDER_TYPE otype, double entryPrice, double slPrice, double riskUsd)
{
   if(sym == "" || riskUsd <= 0.0 || MathAbs(entryPrice - slPrice) <= 0.0)
      return 0.0;

   double pnlPerLot = 0.0;
   bool ok = OrderCalcProfit(otype, sym, 1.0, entryPrice, slPrice, pnlPerLot);
   if(!ok || pnlPerLot >= 0.0)
   {
      double tv = SymbolInfoDouble(sym, SYMBOL_TRADE_TICK_VALUE_LOSS);
      if(tv <= 0.0) tv = SymbolInfoDouble(sym, SYMBOL_TRADE_TICK_VALUE);
      double ts = SymbolInfoDouble(sym, SYMBOL_TRADE_TICK_SIZE);
      if(tv <= 0.0 || ts <= 0.0) return 0.0;
      pnlPerLot = -(MathAbs(entryPrice - slPrice) / ts) * tv;
   }

   double lossPerLot = MathAbs(pnlPerLot);
   if(lossPerLot <= 0.0) return 0.0;

   double minVol  = SymbolInfoDouble(sym, SYMBOL_VOLUME_MIN);
   double maxVol  = SymbolInfoDouble(sym, SYMBOL_VOLUME_MAX);
   double stepVol = SymbolInfoDouble(sym, SYMBOL_VOLUME_STEP);
   if(stepVol <= 0.0) stepVol = 0.01;

   double rawLots = riskUsd / lossPerLot;
   double lots = MathFloor(rawLots / stepVol) * stepVol;
   if(lots < minVol)
   {
      if(minVol * lossPerLot <= riskUsd * 1.35)
         lots = minVol;
      else
         return 0.0;
   }
   if(lots > maxVol) lots = maxVol;
   int vdigits = 2;
   if(stepVol >= 1.0) vdigits = 0;
   else if(stepVol >= 0.1) vdigits = 1;
   else if(stepVol >= 0.01) vdigits = 2;
   else vdigits = 3;
   return NormalizeDouble(lots, vdigits);
}

//+------------------------------------------------------------------+
//| Helper: Count Open Positions / Pending Orders for Magic          |
//+------------------------------------------------------------------+
int CountPositions(long magic)
{
   int cnt = 0;
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      if(g_pos.SelectByIndex(i) && g_pos.Magic() == magic)
         cnt++;
   }
   return cnt;
}

int CountPendingOrders(long magic)
{
   int cnt = 0;
   for(int i = OrdersTotal() - 1; i >= 0; i--)
   {
      if(g_ord.SelectByIndex(i) && g_ord.Magic() == magic)
         cnt++;
   }
   return cnt;
}

//+------------------------------------------------------------------+
//| Helper: Enforce Max-Hold Time-Stop Using Exact Market Bars       |
//+------------------------------------------------------------------+
void CheckBarMaxHold(const string sym, ENUM_TIMEFRAMES tf, long magic, int maxBars)
{
   if(sym == "" || maxBars <= 0) return;
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      if(!g_pos.SelectByIndex(i)) continue;
      if(g_pos.Magic() != magic || g_pos.Symbol() != sym) continue;

      datetime openTime = (datetime)g_pos.Time();
      int barsHeld = iBarShift(sym, tf, openTime, false);
      if(barsHeld >= maxBars)
      {
         g_trade.SetExpertMagicNumber(magic);
         if(!g_trade.PositionClose(g_pos.Ticket()))
            PrintFormat("[TimeExit] Failed closing #%I64u on %s (err %d)", g_pos.Ticket(), sym, GetLastError());
         else
            PrintFormat("[TimeExit] Closed #%I64u on %s after %d bars (%s)", g_pos.Ticket(), sym, barsHeld, EnumToString(tf));
      }
   }
}

//+------------------------------------------------------------------+
//| Helper: Flatten All Portfolio Positions & Pending Orders         |
//+------------------------------------------------------------------+
void EmergencyFlattenAll(const string reason)
{
   PrintFormat("[DAILY GUARD] Triggered (%s). Closing all bot positions & orders!", reason);
   for(int i = OrdersTotal() - 1; i >= 0; i--)
   {
      if(g_ord.SelectByIndex(i))
      {
         long mg = g_ord.Magic();
         if(mg >= MAGIC_GM && mg <= MAGIC_SPX_MR)
            g_trade.OrderDelete(g_ord.Ticket());
      }
   }
   for(int i = PositionsTotal() - 1; i >= 0; i--)
   {
      if(g_pos.SelectByIndex(i))
      {
         long mg = g_pos.Magic();
         if(mg >= MAGIC_GM && mg <= MAGIC_SPX_MR)
         {
            g_trade.SetExpertMagicNumber(mg);
            g_trade.PositionClose(g_pos.Ticket());
         }
      }
   }
}

//+------------------------------------------------------------------+
//| Helper: Normalize & Place Market Order                           |
//+------------------------------------------------------------------+
void OpenMarketTrade(const string sym, ENUM_ORDER_TYPE otype, double riskDist, double rrTarget, double baseWeight, long magic, const string tag)
{
   int digits = (int)SymbolInfoInteger(sym, SYMBOL_DIGITS);
   double ask = SymbolInfoDouble(sym, SYMBOL_ASK);
   double bid = SymbolInfoDouble(sym, SYMBOL_BID);
   if(ask <= 0.0 || bid <= 0.0) return;

   double ep = (otype == ORDER_TYPE_BUY) ? ask : bid;
   double sl = (otype == ORDER_TYPE_BUY) ? (ep - riskDist) : (ep + riskDist);
   double tp = (otype == ORDER_TYPE_BUY) ? (ep + rrTarget * riskDist) : (ep - rrTarget * riskDist);
   sl = NormalizeDouble(sl, digits);
   tp = NormalizeDouble(tp, digits);

   double minStopPts = (double)SymbolInfoInteger(sym, SYMBOL_TRADE_STOPS_LEVEL) * SymbolInfoDouble(sym, SYMBOL_POINT);
   if(MathAbs(ep - sl) <= minStopPts || MathAbs(tp - ep) <= minStopPts)
   {
      PrintFormat("[%s] Stop/TP inside broker StopsLevel on %s. Skipped.", tag, sym);
      return;
   }

   double riskUsd = GetRiskDollars(baseWeight);
   double lots = CalcLotsByRisk(sym, otype, ep, sl, riskUsd);
   if(lots <= 0.0)
   {
      PrintFormat("[%s] Calculated lots=0 on %s (Risk=$%.2f, Dist=%.5f).", tag, sym, riskUsd, riskDist);
      return;
   }

   g_trade.SetExpertMagicNumber(magic);
   g_trade.SetDeviationInPoints(50);
   bool ok = (otype == ORDER_TYPE_BUY)
             ? g_trade.Buy(lots, sym, 0.0, sl, tp, tag)
             : g_trade.Sell(lots, sym, 0.0, sl, tp, tag);

   if(ok)
      PrintFormat("[%s] Opened %s %.2f lots on %s @ ~%.*f SL=%.*f TP=%.*f (Risk ~$%.2f)",
                  tag, (otype == ORDER_TYPE_BUY ? "BUY" : "SELL"), lots, sym, digits, ep, digits, sl, digits, tp, riskUsd);
   else
      PrintFormat("[%s] OrderSend failed on %s: ret=%d %s", tag, sym, g_trade.ResultRetcode(), g_trade.ResultRetcodeDescription());
}

//+------------------------------------------------------------------+
//| Helper: Process Standard EMA Crossover Engine                    |
//+------------------------------------------------------------------+
void ProcessEmaEngine(const string sym, ENUM_TIMEFRAMES tf, int hFast, int hSlow, int hAtr,
                      double minRisk, double rrTarget, double baseWeight, bool longOnly, bool useSwingSL,
                      int maxHoldBars, long magic, datetime &lastBar, const string tag)
{
   if(sym == "" || hFast == INVALID_HANDLE || hSlow == INVALID_HANDLE) return;

   datetime curBar = iTime(sym, tf, 0);
   if(curBar == 0 || curBar == lastBar) return;
   lastBar = curBar;

   CheckBarMaxHold(sym, tf, magic, maxHoldBars);
   if(CountPositions(magic) > 0) return;

   double ef[], es[];
   ArraySetAsSeries(ef, true);
   ArraySetAsSeries(es, true);
   if(CopyBuffer(hFast, 0, 0, 3, ef) < 3 || CopyBuffer(hSlow, 0, 0, 3, es) < 3) return;

   bool bull = (ef[2] <= es[2]) && (ef[1] > es[1]);
   bool bear = (ef[2] >= es[2]) && (ef[1] < es[1]);
   if(!bull && !bear) return;
   if(longOnly && !bull) return;

   double risk = 0.0;
   if(useSwingSL)
   {
      int idxLow = iLowest(sym, tf, MODE_LOW, 5, 1);
      if(idxLow < 0) return;
      double swLow = iLow(sym, tf, idxLow);
      double ask = SymbolInfoDouble(sym, SYMBOL_ASK);
      risk = MathMax(ask - swLow, minRisk);
   }
   else
   {
      if(hAtr == INVALID_HANDLE) return;
      double atr[];
      ArraySetAsSeries(atr, true);
      if(CopyBuffer(hAtr, 0, 0, 2, atr) < 2) return;
      risk = MathMax(2.0 * atr[1], minRisk);
   }

   OpenMarketTrade(sym, bull ? ORDER_TYPE_BUY : ORDER_TYPE_SELL, risk, rrTarget, baseWeight, magic, tag);
}

//+------------------------------------------------------------------+
//| Engine 8: NQ 4H Range-Regime BB(25, 2.50) + ADX(14)<25 Mean Rev  |
//+------------------------------------------------------------------+
void ProcessNQMeanReversion()
{
   if(!InpEnable_NQ_MR || g_symNQ == "" || g_hNQMR_Bands == INVALID_HANDLE ||
      g_hNQMR_Adx == INVALID_HANDLE || g_hNQMR_Atr == INVALID_HANDLE) return;

   datetime curBar = iTime(g_symNQ, PERIOD_H4, 0);
   if(curBar == 0 || curBar == g_lastBar_NQ_MR) return;
   g_lastBar_NQ_MR = curBar;

   CheckBarMaxHold(g_symNQ, PERIOD_H4, MAGIC_NQ_MR, 300);
   if(CountPositions(MAGIC_NQ_MR) > 0) return;

   double bbUp[], bbLo[], adx[], atr[];
   ArraySetAsSeries(bbUp, true);
   ArraySetAsSeries(bbLo, true);
   ArraySetAsSeries(adx, true);
   ArraySetAsSeries(atr, true);

   if(CopyBuffer(g_hNQMR_Bands, 1, 0, 2, bbUp) < 2) return;
   if(CopyBuffer(g_hNQMR_Bands, 2, 0, 2, bbLo) < 2) return;
   if(CopyBuffer(g_hNQMR_Adx,   0, 0, 2, adx)  < 2) return;
   if(CopyBuffer(g_hNQMR_Atr,   0, 0, 2, atr)  < 2) return;

   if(adx[1] >= 25.0) return;

   double cl1 = iClose(g_symNQ, PERIOD_H4, 1);
   if(cl1 <= 0.0) return;

   bool bull = (cl1 < bbLo[1]);
   bool bear = (cl1 > bbUp[1]);
   if(!bull && !bear) return;

   double risk = MathMax(2.5 * atr[1], 5.0);
   OpenMarketTrade(g_symNQ, bull ? ORDER_TYPE_BUY : ORDER_TYPE_SELL, risk, 3.0, 0.0015, MAGIC_NQ_MR, "E8_NQ_4h_BB");
}

//+------------------------------------------------------------------+
//| Engine 9: Gold 1H BB(30, 1.75) Snap-Back + SMA(200) Trend Filter |
//+------------------------------------------------------------------+
void ProcessXAUMeanReversion()
{
   if(!InpEnable_XAU_MR || g_symGold == "" || g_hXAUMR_Bands == INVALID_HANDLE ||
      g_hXAUMR_Sma200 == INVALID_HANDLE || g_hXAUMR_Atr == INVALID_HANDLE) return;

   datetime curBar = iTime(g_symGold, PERIOD_H1, 0);
   if(curBar == 0 || curBar == g_lastBar_XAU_MR) return;
   g_lastBar_XAU_MR = curBar;

   CheckBarMaxHold(g_symGold, PERIOD_H1, MAGIC_XAU_MR, 300);
   if(CountPositions(MAGIC_XAU_MR) > 0) return;

   double bbUp[], bbLo[], sma[], atr[];
   ArraySetAsSeries(bbUp, true);
   ArraySetAsSeries(bbLo, true);
   ArraySetAsSeries(sma, true);
   ArraySetAsSeries(atr, true);

   if(CopyBuffer(g_hXAUMR_Bands,  1, 0, 3, bbUp) < 3) return;
   if(CopyBuffer(g_hXAUMR_Bands,  2, 0, 3, bbLo) < 3) return;
   if(CopyBuffer(g_hXAUMR_Sma200, 0, 0, 3, sma)  < 3) return;
   if(CopyBuffer(g_hXAUMR_Atr,    0, 0, 2, atr)  < 2) return;

   double cl1 = iClose(g_symGold, PERIOD_H1, 1);
   double cl2 = iClose(g_symGold, PERIOD_H1, 2);
   if(cl1 <= 0.0 || cl2 <= 0.0) return;

   bool bull = (cl2 < bbLo[2]) && (cl1 >= bbLo[1]) && (cl1 > sma[1]);
   bool bear = (cl2 > bbUp[2]) && (cl1 <= bbUp[1]) && (cl1 < sma[1]);
   if(!bull && !bear) return;

   double risk = MathMax(3.0 * atr[1], 2.0);
   OpenMarketTrade(g_symGold, bull ? ORDER_TYPE_BUY : ORDER_TYPE_SELL, risk, 3.0, 0.0015, MAGIC_XAU_MR, "E9_XAU_1h_BB");
}

//+------------------------------------------------------------------+
//| Engine 10: SPX 4H BB(30, 2.50) Snap-Back Both-Dirs 2RR           |
//+------------------------------------------------------------------+
void ProcessSPXMeanReversion()
{
   if(!InpEnable_SPX_MR || g_symSPX == "" || g_hSPXMR_Bands == INVALID_HANDLE ||
      g_hSPXMR_Atr == INVALID_HANDLE) return;

   datetime curBar = iTime(g_symSPX, PERIOD_H4, 0);
   if(curBar == 0 || curBar == g_lastBar_SPX_MR) return;
   g_lastBar_SPX_MR = curBar;

   CheckBarMaxHold(g_symSPX, PERIOD_H4, MAGIC_SPX_MR, 300);
   if(CountPositions(MAGIC_SPX_MR) > 0) return;

   double bbUp[], bbLo[], atr[];
   ArraySetAsSeries(bbUp, true);
   ArraySetAsSeries(bbLo, true);
   ArraySetAsSeries(atr, true);

   if(CopyBuffer(g_hSPXMR_Bands, 1, 0, 3, bbUp) < 3) return;
   if(CopyBuffer(g_hSPXMR_Bands, 2, 0, 3, bbLo) < 3) return;
   if(CopyBuffer(g_hSPXMR_Atr,   0, 0, 2, atr)  < 2) return;

   double cl1 = iClose(g_symSPX, PERIOD_H4, 1);
   double cl2 = iClose(g_symSPX, PERIOD_H4, 2);
   if(cl1 <= 0.0 || cl2 <= 0.0) return;

   bool bull = (cl2 < bbLo[2]) && (cl1 >= bbLo[1]);
   bool bear = (cl2 > bbUp[2]) && (cl1 <= bbUp[1]);
   if(!bull && !bear) return;

   double risk = MathMax(2.5 * atr[1], 2.0);
   OpenMarketTrade(g_symSPX, bull ? ORDER_TYPE_BUY : ORDER_TYPE_SELL, risk, 2.0, 0.0015, MAGIC_SPX_MR, "E10_SPX_4h_BB");
}

//+------------------------------------------------------------------+
//| Engine 1: Gold Daily Manipulation (D1 Outside Bar + 50% Limit)   |
//+------------------------------------------------------------------+
void ProcessGoldManipulation()
{
   if(!InpEnable_GM || g_symGold == "" || g_hGM_Ema20 == INVALID_HANDLE || g_hGM_Ema50 == INVALID_HANDLE) return;

   datetime curD1 = iTime(g_symGold, PERIOD_D1, 0);
   if(curD1 == 0 || curD1 == g_lastBar_GM) return;
   g_lastBar_GM = curD1;

   if(CountPositions(MAGIC_GM) > 0 || CountPendingOrders(MAGIC_GM) > 0) return;

   double h1 = iHigh(g_symGold, PERIOD_D1, 1), l1 = iLow(g_symGold, PERIOD_D1, 1);
   double o1 = iOpen(g_symGold, PERIOD_D1, 1), c1 = iClose(g_symGold, PERIOD_D1, 1);
   double h2 = iHigh(g_symGold, PERIOD_D1, 2), l2 = iLow(g_symGold, PERIOD_D1, 2);
   if(h1 <= 0 || h2 <= 0) return;

   bool isOutside = (l1 < l2) && (h1 > h2);
   if(!isOutside) return;

   double e20[], e50[];
   ArraySetAsSeries(e20, true);
   ArraySetAsSeries(e50, true);
   if(CopyBuffer(g_hGM_Ema20, 0, 0, 2, e20) < 2 || CopyBuffer(g_hGM_Ema50, 0, 0, 2, e50) < 2) return;

   bool bullSig = (c1 > o1) && (e20[1] >= e50[1]);
   bool bearSig = (c1 < o1) && (e20[1] <= e50[1]);
   if(!bullSig && !bearSig) return;

   int digits = (int)SymbolInfoInteger(g_symGold, SYMBOL_DIGITS);
   double entryP = NormalizeDouble((h1 + l1) * 0.5, digits);
   double slP    = NormalizeDouble(bullSig ? l1 : h1, digits);
   double riskPts = MathAbs(entryP - slP);
   if(riskPts < 0.50) return;

   double tpP = NormalizeDouble(bullSig ? (entryP + 2.0 * riskPts) : (entryP - 2.0 * riskPts), digits);
   double ask = SymbolInfoDouble(g_symGold, SYMBOL_ASK);
   double bid = SymbolInfoDouble(g_symGold, SYMBOL_BID);
   double minDist = (double)SymbolInfoInteger(g_symGold, SYMBOL_TRADE_STOPS_LEVEL) * SymbolInfoDouble(g_symGold, SYMBOL_POINT);

   double riskUsd = GetRiskDollars(0.0035);
   ENUM_ORDER_TYPE calcType = bullSig ? ORDER_TYPE_BUY : ORDER_TYPE_SELL;
   double lots = CalcLotsByRisk(g_symGold, calcType, entryP, slP, riskUsd);
   if(lots <= 0.0) return;

   if(bullSig && entryP >= ask - minDist)
   {
      PrintFormat("[E1_GM] 50%% BuyLimit %.2f >= Ask %.2f — skipping invalid limit placement.", entryP, ask);
      return;
   }
   if(!bullSig && entryP <= bid + minDist)
   {
      PrintFormat("[E1_GM] 50%% SellLimit %.2f <= Bid %.2f — skipping invalid limit placement.", entryP, bid);
      return;
   }

   datetime expiry = TimeCurrent() + 72 * 3600;
   g_trade.SetExpertMagicNumber(MAGIC_GM);
   bool ok = bullSig
             ? g_trade.BuyLimit(lots, entryP, g_symGold, slP, tpP, ORDER_TIME_SPECIFIED, expiry, "E1_GoldManip")
             : g_trade.SellLimit(lots, entryP, g_symGold, slP, tpP, ORDER_TIME_SPECIFIED, expiry, "E1_GoldManip");

   if(ok)
      PrintFormat("[E1_GM] Placed %s %.2f lots on %s @ %.2f SL=%.2f TP=%.2f (Exp 72h)",
                  (bullSig ? "BUY_LIMIT" : "SELL_LIMIT"), lots, g_symGold, entryP, slP, tpP);
   else
      PrintFormat("[E1_GM] Limit failed: ret=%d %s", g_trade.ResultRetcode(), g_trade.ResultRetcodeDescription());
}

//+------------------------------------------------------------------+
//| Expert initialization                                            |
//+------------------------------------------------------------------+
int OnInit()
{
   if(AccountInfoInteger(ACCOUNT_MARGIN_MODE) != ACCOUNT_MARGIN_MODE_RETAIL_HEDGING)
      Print("WARNING: Account is not in Hedge mode! XAUUSD (E1/E3/E9), NQ (E2/E8), and US500 (E5/E10) require Hedge mode to stay independent.");

   g_symGold = (InpEnable_GM || InpEnable_G1H || InpEnable_XAU_MR) ? ResolveSymbol(InpSymGold, "XAUUSD.r", "GOLD", "", "") : "";
   g_symNQ   = (InpEnable_NQ || InpEnable_NQ_MR)                     ? ResolveSymbol(InpSymNQ, "NAS100", "US100", "USTEC.r", "NDX") : "";
   g_symDAX  = InpEnable_DAX                                         ? ResolveSymbol(InpSymDAX, "GER40", "DAX40", "DE40.r", "GER30") : "";
   g_symSPX  = (InpEnable_SPX || InpEnable_SPX_MR)                   ? ResolveSymbol(InpSymSPX, "SPX500", "US500.r", "SP500", "") : "";
   g_symJPX  = InpEnable_JPX                                         ? ResolveSymbol(InpSymJPX, "JPN225", "JP225.r", "NI225", "JPXJPY") : "";
   g_symEUR  = InpEnable_EUR                                         ? ResolveSymbol(InpSymEUR, "EURUSD.r", "EURUSD+", "EURUSDm", "") : "";

   if(g_symGold != "")
   {
      g_hGM_Ema20     = iMA(g_symGold, PERIOD_D1, 20, 0, MODE_EMA, PRICE_CLOSE);
      g_hGM_Ema50     = iMA(g_symGold, PERIOD_D1, 50, 0, MODE_EMA, PRICE_CLOSE);
      g_hG1H_EmaF     = iMA(g_symGold, PERIOD_H1, 5,  0, MODE_EMA, PRICE_CLOSE);
      g_hG1H_EmaS     = iMA(g_symGold, PERIOD_H1, 35, 0, MODE_EMA, PRICE_CLOSE);
      g_hXAUMR_Bands  = iBands(g_symGold, PERIOD_H1, 30, 0, 1.75, PRICE_CLOSE);
      g_hXAUMR_Sma200 = iMA(g_symGold, PERIOD_H1, 200, 0, MODE_SMA, PRICE_CLOSE);
      g_hXAUMR_Atr    = iATR(g_symGold, PERIOD_H1, 14);
   }
   if(g_symNQ != "")
   {
      g_hNQ_EmaF    = iMA(g_symNQ, PERIOD_M15, 60,  0, MODE_EMA, PRICE_CLOSE);
      g_hNQ_EmaS    = iMA(g_symNQ, PERIOD_M15, 180, 0, MODE_EMA, PRICE_CLOSE);
      g_hNQ_Atr     = iATR(g_symNQ, PERIOD_M15, 14);
      g_hNQMR_Bands = iBands(g_symNQ, PERIOD_H4, 25, 0, 2.50, PRICE_CLOSE);
      g_hNQMR_Adx   = iADX(g_symNQ, PERIOD_H4, 14);
      g_hNQMR_Atr   = iATR(g_symNQ, PERIOD_H4, 14);
   }
   if(g_symDAX != "")
   {
      g_hDAX_EmaF = iMA(g_symDAX, PERIOD_M15, 25, 0, MODE_EMA, PRICE_CLOSE);
      g_hDAX_EmaS = iMA(g_symDAX, PERIOD_M15, 40, 0, MODE_EMA, PRICE_CLOSE);
      g_hDAX_Atr  = iATR(g_symDAX, PERIOD_M15, 14);
   }
   if(g_symSPX != "")
   {
      g_hSPX_EmaF    = iMA(g_symSPX, PERIOD_H4, 25, 0, MODE_EMA, PRICE_CLOSE);
      g_hSPX_EmaS    = iMA(g_symSPX, PERIOD_H4, 50, 0, MODE_EMA, PRICE_CLOSE);
      g_hSPX_Atr     = iATR(g_symSPX, PERIOD_H4, 14);
      g_hSPXMR_Bands = iBands(g_symSPX, PERIOD_H4, 30, 0, 2.50, PRICE_CLOSE);
      g_hSPXMR_Atr   = iATR(g_symSPX, PERIOD_H4, 14);
   }
   if(g_symJPX != "")
   {
      g_hJPX_EmaF = iMA(g_symJPX, PERIOD_M30, 5,  0, MODE_EMA, PRICE_CLOSE);
      g_hJPX_EmaS = iMA(g_symJPX, PERIOD_M30, 15, 0, MODE_EMA, PRICE_CLOSE);
      g_hJPX_Atr  = iATR(g_symJPX, PERIOD_M30, 14);
   }
   if(g_symEUR != "")
   {
      g_hEUR_EmaF = iMA(g_symEUR, PERIOD_H1, 30, 0, MODE_EMA, PRICE_CLOSE);
      g_hEUR_EmaS = iMA(g_symEUR, PERIOD_H1, 50, 0, MODE_EMA, PRICE_CLOSE);
      g_hEUR_Atr  = iATR(g_symEUR, PERIOD_H1, 14);
   }

   if(g_symGold != "") { g_lastBar_GM = iTime(g_symGold, PERIOD_D1, 0); g_lastBar_G1H = iTime(g_symGold, PERIOD_H1, 0); g_lastBar_XAU_MR = iTime(g_symGold, PERIOD_H1, 0); }
   if(g_symNQ   != "") { g_lastBar_NQ = iTime(g_symNQ, PERIOD_M15, 0);  g_lastBar_NQ_MR = iTime(g_symNQ, PERIOD_H4, 0); }
   if(g_symDAX  != "") g_lastBar_DAX = iTime(g_symDAX,  PERIOD_M15, 0);
   if(g_symSPX  != "") { g_lastBar_SPX = iTime(g_symSPX, PERIOD_H4, 0); g_lastBar_SPX_MR = iTime(g_symSPX, PERIOD_H4, 0); }
   if(g_symJPX  != "") g_lastBar_JPX = iTime(g_symJPX,  PERIOD_M30, 0);
   if(g_symEUR  != "") g_lastBar_EUR = iTime(g_symEUR,  PERIOD_H1,  0);

   EventSetTimer(5);
   PrintFormat("ConfigE 10-Engine EA Initialized | Mult=%.2fx | FixedCap=%s | Syms: Au=%s NQ=%s DAX=%s SPX=%s JPX=%s EUR=%s",
               GetActiveMultiplier(), (IsFixedCapitalMode() ? "YES" : "NO"),
               g_symGold, g_symNQ, g_symDAX, g_symSPX, g_symJPX, g_symEUR);
   return INIT_SUCCEEDED;
}

//+------------------------------------------------------------------+
//| Expert deinitialization                                          |
//+------------------------------------------------------------------+
void OnDeinit(const int reason)
{
   EventKillTimer();
   int handles[27];
   handles[0]=g_hGM_Ema20;    handles[1]=g_hGM_Ema50;
   handles[2]=g_hNQ_EmaF;     handles[3]=g_hNQ_EmaS;     handles[4]=g_hNQ_Atr;
   handles[5]=g_hG1H_EmaF;    handles[6]=g_hG1H_EmaS;
   handles[7]=g_hDAX_EmaF;    handles[8]=g_hDAX_EmaS;    handles[9]=g_hDAX_Atr;
   handles[10]=g_hSPX_EmaF;   handles[11]=g_hSPX_EmaS;   handles[12]=g_hSPX_Atr;
   handles[13]=g_hJPX_EmaF;   handles[14]=g_hJPX_EmaS;   handles[15]=g_hJPX_Atr;
   handles[16]=g_hEUR_EmaF;   handles[17]=g_hEUR_EmaS;   handles[18]=g_hEUR_Atr;
   handles[19]=g_hNQMR_Bands; handles[20]=g_hNQMR_Adx;   handles[21]=g_hNQMR_Atr;
   handles[22]=g_hXAUMR_Bands;handles[23]=g_hXAUMR_Sma200;handles[24]=g_hXAUMR_Atr;
   handles[25]=g_hSPXMR_Bands;handles[26]=g_hSPXMR_Atr;
   for(int i = 0; i < 27; i++)
      if(handles[i] != INVALID_HANDLE) IndicatorRelease(handles[i]);
   Comment("");
}

//+------------------------------------------------------------------+
//| Check Daily Floating Loss Guard                                  |
//+------------------------------------------------------------------+
void UpdateDailyGuard()
{
   MqlDateTime dt;
   TimeToStruct(TimeCurrent(), dt);
   int ymd = dt.year * 10000 + dt.mon * 100 + dt.day;
   double eq = AccountInfoDouble(ACCOUNT_EQUITY);

   if(ymd != g_guardDayYMD)
   {
      g_guardDayYMD    = ymd;
      g_dayStartEquity = eq;
      g_haltedToday    = false;
   }

   if(InpUseDailyLossGuard && !g_haltedToday)
   {
      double drop = g_dayStartEquity - eq;
      if(drop >= InpDailyMaxLossUsd)
      {
         g_haltedToday = true;
         EmergencyFlattenAll(StringFormat("Drop $%.2f >= $%.2f", drop, InpDailyMaxLossUsd));
      }
   }
}

//+------------------------------------------------------------------+
//| Core Multi-Symbol Polling Loop (Runs on Tick & 5s Timer)         |
//+------------------------------------------------------------------+
void RunEngines()
{
   UpdateDailyGuard();
   if(g_haltedToday)
   {
      if(InpDrawDashboard)
         Comment(StringFormat("CONFIG E 10-ENGINE | HALTED TODAY BY DAILY LOSS GUARD (DayStart=$%.0f, Eq=$%.0f)",
                 g_dayStartEquity, AccountInfoDouble(ACCOUNT_EQUITY)));
      return;
   }

   // E1: Gold Daily Manipulation (D1 outside bar -> 50% Limit, 72h expiry, 2.0R)
   ProcessGoldManipulation();

   // E2: NQ 15m EMA 60/180 10RR Long-Only (Pure TP/SL)
   if(InpEnable_NQ)
      ProcessEmaEngine(g_symNQ, PERIOD_M15, g_hNQ_EmaF, g_hNQ_EmaS, g_hNQ_Atr,
                       5.0, 10.0, 0.0015, true, false, 0, MAGIC_NQ, g_lastBar_NQ, "E2_NQ_15m");

   // E3: Gold 1H EMA 5/35 4RR Long-Only (5-bar swing SL min $2, 400-bar max hold)
   if(InpEnable_G1H)
      ProcessEmaEngine(g_symGold, PERIOD_H1, g_hG1H_EmaF, g_hG1H_EmaS, INVALID_HANDLE,
                       2.0, 4.0, 0.0015, true, true, 400, MAGIC_G1H, g_lastBar_G1H, "E3_Gold_1H");

   // E4: DAX 15m EMA 25/40 8RR Both-Dirs (2x ATR min 10pt, 960-bar / 10d max hold)
   if(InpEnable_DAX)
      ProcessEmaEngine(g_symDAX, PERIOD_M15, g_hDAX_EmaF, g_hDAX_EmaS, g_hDAX_Atr,
                       10.0, 8.0, 0.0015, false, false, 960, MAGIC_DAX, g_lastBar_DAX, "E4_DAX_15m");

   // E5: SPX 4h EMA 25/50 6RR Long-Only (2x ATR min 2pt, 90-bar / 15d max hold)
   if(InpEnable_SPX)
      ProcessEmaEngine(g_symSPX, PERIOD_H4, g_hSPX_EmaF, g_hSPX_EmaS, g_hSPX_Atr,
                       2.0, 6.0, 0.0015, true, false, 90, MAGIC_SPX, g_lastBar_SPX, "E5_SPX_4h");

   // E6: JPX 30m EMA 5/15 10RR Long-Only (Pure TP/SL, 2x ATR min 20pt)
   if(InpEnable_JPX)
      ProcessEmaEngine(g_symJPX, PERIOD_M30, g_hJPX_EmaF, g_hJPX_EmaS, g_hJPX_Atr,
                       20.0, 10.0, 0.0015, true, false, 0, MAGIC_JPX, g_lastBar_JPX, "E6_JPX_30m");

   // E7: EURUSD 1h EMA 30/50 4RR Both-Dirs (Pure TP/SL, 2x ATR min 3.0 pips / 0.00030)
   if(InpEnable_EUR)
      ProcessEmaEngine(g_symEUR, PERIOD_H1, g_hEUR_EmaF, g_hEUR_EmaS, g_hEUR_Atr,
                       0.00030, 4.0, 0.0015, false, false, 0, MAGIC_EUR, g_lastBar_EUR, "E7_EUR_1h");

   // E8: NQ 4H Range-Regime BB(25,2.50) + ADX(14)<25 3RR Both-Dirs (2.5x ATR min 5pt, 300-bar max hold)
   ProcessNQMeanReversion();

   // E9: Gold 1H BB(30,1.75) Snap-Back + SMA(200) Trend Filter 3RR Both-Dirs (3.0x ATR min $2, 300-bar max hold)
   ProcessXAUMeanReversion();

   // E10: SPX 4H BB(30,2.50) Snap-Back 2RR Both-Dirs (2.5x ATR min 2pt, 300-bar max hold)
   ProcessSPXMeanReversion();

   if(InpDrawDashboard)
   {
      double eq = AccountInfoDouble(ACCOUNT_EQUITY);
      double gmRisk = GetRiskDollars(0.0035);
      double emaRisk = GetRiskDollars(0.0015);
      Comment(StringFormat(
         "CONFIG E 10-ENGINE PORTFOLIO EA (Trend + 3x Mean-Reversion)\n"
         "Mode Mult: %.2fx (%s) | GM Risk: $%.0f | EMA/MR Risk: $%.0f\n"
         "Equity: $%.2f | DayStart: $%.2f | DayDrop: $%.2f / $%.0f\n"
         "Symbols -> Gold:%s (%d+%dMR) | NQ:%s (%d+%dMR) | DAX:%s (%d) | SPX:%s (%d+%dMR) | JPX:%s (%d) | EUR:%s (%d)\n"
         "Gold D1=%d pos + %d lim | Broker Time: %s",
         GetActiveMultiplier(), (IsFixedCapitalMode() ? "Fixed Prop" : "Compounding"),
         gmRisk, emaRisk, eq, g_dayStartEquity, (g_dayStartEquity - eq), InpDailyMaxLossUsd,
         g_symGold, CountPositions(MAGIC_G1H), CountPositions(MAGIC_XAU_MR),
         g_symNQ, CountPositions(MAGIC_NQ), CountPositions(MAGIC_NQ_MR),
         g_symDAX, CountPositions(MAGIC_DAX),
         g_symSPX, CountPositions(MAGIC_SPX), CountPositions(MAGIC_SPX_MR),
         g_symJPX, CountPositions(MAGIC_JPX), g_symEUR, CountPositions(MAGIC_EUR),
         CountPositions(MAGIC_GM), CountPendingOrders(MAGIC_GM), TimeToString(TimeCurrent(), TIME_DATE|TIME_MINUTES)
      ));
   }
}

void OnTick()  { RunEngines(); }
void OnTimer() { RunEngines(); }
//+------------------------------------------------------------------+
