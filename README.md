# TradeJournalLite

Summarize closed cash-equity paper trades with costs, win rate and realized P&L.

## Getting started
Python 3.10+; no third-party dependencies. From the repository directory:

```sh
python -m tradejournallite examples/demo.csv
python -m unittest discover -s tests -v
```

The included example is synthetic. Replace it locally with your own file.

## Limitations
For completed round trips only. Provide trades in closing-time order for realized drawdown. All inputs must be in the same currency; fees are supplied by the user. Does not reconstruct positions or calculate tax, unrealized drawdown, or live quotes. No recommendations, order placement or return guarantees.

## ગુજરાતી
પેપર ટ્રેડના પૂર્ણ થયેલા ટ્રેડ પરથી ખર્ચ બાદ નફો-નુકસાન અને Win Rate ગણે છે. કોઈ ઓર્ડર આપતું નથી.

## Contributions
Bug reports, test cases and documentation improvements are welcome. Please use
synthetic examples and never submit personal records, API keys, client data,
or confidential workplace material.

MIT License.
