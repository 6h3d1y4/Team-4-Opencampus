# Data fact sheet: forecasting tomorrow's baking

**For:** the operations manager · **From:** Team 4 (Alina, Rohan, Sailan, Veronique) · **Status:** session 4, first results

**Your question:** *How much of each product group should we bake for tomorrow?* We forecast tomorrow's **sales per product group**, which you convert into quantities using your prices. The forecast uses only what you know the afternoon before.

## Which data we use

| Data | What it contains | Period |
|---|---|---|
| Sales of the branch | Daily sales for 6 product groups: bread, rolls, croissants, confectionery, cakes, seasonal bread | 1 Jul 2013 – 31 Jul 2018 (1,819 sales days) |
| Weather in Kiel | Daily temperature, cloud cover, wind, weather type (rain, snow …) | 2012 – Jul 2019 |
| Kiel Week | The 9 festival days each year | 2012 – 2019 |
| Holidays (added by us) | Public holidays and school holidays in Schleswig-Holstein, from official calendars | 2012 – summer 2019 |

The year Aug 2018 – Jul 2019 is kept back to test our forecasts, so we can show how well they would have worked.

## What is missing, and what this means

- **Sales, not demand.** On a day a product sold out, the data shows what was sold, not what customers wanted. So the forecast can't tell you whether more would have sold.
- **No quantities, prices or waste.** Our forecasts are in sales; you translate them into how many items to bake.
- **38 days without any sales**, mostly closed holidays (Christmas, New Year, Good Friday). We don't forecast closed days. Some ordinary days are also empty (e.g. 7 Jul 2016). *Do you know why?*
- **Few special cases.** The data has only 5 Kiel Weeks and 5 seasonal-bread seasons, so results for them are less certain.
- **Measured weather, not the forecast.** In daily use you would only have tomorrow's weather forecast, so real results will be slightly less accurate.
- **Sales fell about 17 % from 2014 to 2016** and have been stable since.

## First answers to our hypotheses

We compared each day with similar normal days (same product group, weekday, month and year). These numbers describe 2013–2018; they are not yet tested on new data.

1. **People stock up before closed days: yes, clearly.** On the day before Christmas, New Year and Good Friday, bread sells about **2.3×** a normal day, rolls about **1.6×**, cakes about **1.4×**. This happened on 19 of 20 such days. Confectionery doesn't rise.
2. **School holidays lower bread and roll sales: no, the opposite.** During school holidays, rolls sell about **20 %** and croissants about **25 %** more than on similar days outside them. In the summer holidays it's about 30–40 % more. Tourists may be the reason. School holidays stay in the forecast.
3. **Kiel Week raises rolls and croissants: yes, every year.** Rolls sell **+17 to +31 %**, croissants **+14 to +30 %**, in all 5 Kiel Weeks. Unlike we expected, cakes and mostly confectionery rise too.
4. **Warm, dry weather sells more: only a little.** Once the season is taken into account, weather changes sales by only a few percent. Hot days (25 °C and above) add about **+7 %** to rolls and croissants; rain changes little. The weekday and the calendar matter far more than the weather.

**Still open:** does a forecast model beat your "same day last year" habit, and for which product groups? We'll answer this in the next step and tell you where the simple rule is good enough.
