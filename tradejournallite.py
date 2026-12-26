"""Summarize closed cash-equity paper trades with costs, win rate and realized P&L."""

import argparse
import csv
import json
from decimal import Decimal, InvalidOperation

def money(value):
    try:
        result=Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError("Invalid numeric value") from exc
    if not result.is_finite(): raise ValueError("Non-finite value")
    return result

def summarize(rows):
    """Each row is a complete round-trip trade; no orders or signals."""
    pnl=[]; by_symbol={}; seen=set()
    for row in rows:
        trade_id=str(row["trade_id"]).strip()
        symbol=str(row["symbol"]).strip().upper()
        if not trade_id or not symbol or trade_id in seen:
            raise ValueError("Missing or duplicate trade identifier/symbol")
        seen.add(trade_id)
        side=str(row["side"]).lower().strip()
        if side not in ("long","short"): raise ValueError("Side must be long or short")
        qty,entry,exit,fee=(money(row[k]) for k in ("quantity","entry","exit","fees"))
        if qty<=0 or qty!=qty.to_integral_value() or entry<=0 or exit<=0 or fee<0:
            raise ValueError("Invalid quantity, price or fees")
        net=(exit-entry)*qty*(1 if side=="long" else -1)-fee
        pnl.append(net); by_symbol[symbol]=by_symbol.get(symbol,Decimal(0))+net
    equity=peak=max_dd=Decimal(0)
    for net in pnl:
        equity+=net; peak=max(peak,equity); max_dd=max(max_dd,peak-equity)
    winners=sum(x>0 for x in pnl)
    return {"trades":len(pnl),"wins":winners,"losses":sum(x<0 for x in pnl),
            "breakeven":sum(x==0 for x in pnl),
            "win_rate_pct":str((Decimal(winners)*100/len(pnl)).quantize(Decimal("0.01"))) if pnl else "0.00",
            "net_pnl":str(sum(pnl,Decimal(0))),"max_realized_drawdown":str(max_dd),
            "pnl_by_symbol":{k:str(v) for k,v in sorted(by_symbol.items())}}

def main():
    p=argparse.ArgumentParser(description="Summarize a paper-trading journal")
    p.add_argument("csv_file")
    args=p.parse_args()
    with open(args.csv_file,encoding="utf-8-sig",newline="") as f:
        print(json.dumps(summarize(csv.DictReader(f)),indent=2))

if __name__ == "__main__":
    main()
