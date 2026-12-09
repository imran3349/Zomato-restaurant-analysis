# 🍽️ Eating Out in Delhi NCR: What 9,551 Zomato Restaurants Tell Us

> Does a higher price mean a better restaurant? 
>Which cuisines are loved, not just common? 
>Where do you get the most quality per rupee?
> I answered these with SQL (DuckDB), Python, and an interactive Streamlit dashboard.

![Dashboard](images/dashboard.png)

---

## The questions

| # | Question | Short answer |
|---|---|---|
| 1 | Where are the restaurants?
| Overwhelmingly India, and within it Delhi NCR |
| 2 | Are the most popular cuisines also the best rated? 
| No. Popularity and quality are different things |
| 3 | Does paying more get you a better restaurant? 
| Only if you look at the price *tier*, not the raw price |
| 4 | Do table booking and online delivery matter? 
| Table booking goes with higher ratings, delivery does not |
| 5 | Where is the best value? 
| Cheap street food and sweet shops in Delhi and Amritsar |

---

## What I found

### 1. The data is really about Delhi NCR
New Delhi has 5,473 restaurants, Gurgaon 1,118, and Noida 1,080. India makes up about 91% of the dataset, so every conclusion here is a statement about **Delhi NCR**, not about the world.

### 2. Popular is not the same as good
The most common cuisines are **North Indian, Chinese, and Fast Food**. The highest rated are **Brazilian, International, and Indian**. I only counted cuisines with at least 20 restaurants, so a handful of lucky restaurants can't win.

### 3. Raw price lies, price tier tells the truth
| Measure | Correlation with rating |
|---|---|
| Raw cost for two | **0.077** (almost none) |
| Zomato's 1-4 price tier | **0.403** (moderate) |

The reason is that raw cost mixes currencies. 10 dollars and 10 rupees look the same as numbers but are not the same price. The price tier is assigned within each market, so it compares like with like. Average rating rises with every tier.

### 4. Table booking helps, delivery doesn't
| Feature | Without | With |
|---|---|---|
| Table booking | 3.41 | **3.59** |
| Online delivery | 3.47 | 3.38 |

This is **correlation, not causation**. Table booking is probably a sign of an established, higher-end restaurant, not a cause of better ratings. Delivery shows no advantage, and restaurants with it are even slightly lower on average.

### 5. Best value is street food
I scored each well-rated restaurant (4.0 or higher) as rating divided by cost for two. The winner is **Jung Bahadur Kachori Wala** in New Delhi: a 4.1 rating at 50 rupees for two.

---

## Decisions I made (and why)

- **Unrated restaurants are excluded.** A rating of 0 means "not rated yet", not "rated zero". Counting them as zeros would drag every average down.
- **Best value is India only.** The dataset mixes currencies. Without this filter, a 10 dollar US restaurant would beat a 10 rupee Indian one on cost alone, which is meaningless.
- **At least 50 votes for best value.** A 4.9 from three reviews is noise.
- **At least 20 restaurants per cuisine.** Same reason: protect against small samples.
- **All logic lives in SQL.** Every query is a named block in `queries.sql`, and the notebook and the dashboard call the same ones, so the results can't disagree.

---

## Limitations

- Ratings reflect Zomato users, who may not represent all diners.
- The data is a single snapshot, so I can't say anything about change over time.
- 91% of the data is one region, so cross-country comparisons are weak.
- Everything here is correlation. Nothing proves that price, booking, or delivery *causes* a rating.

---

## Explore it yourself

The dashboard has a **city filter** and a **minimum rating slider**, plus a searchable table of restaurants.

```
streamlit run app.py
```

---

## How it's built

```
├── queries.sql         # every analysis query, as named blocks
├── db.py               # loads data into DuckDB, exposes run_query()
├── app.py              # Streamlit dashboard
├── notebooks/
│   └── analysis.ipynb  # charts and written interpretation
├── download_data.py    # fetches the dataset from Kaggle
├── images/             # saved charts and screenshots
└── requirements.txt
```

**Tools:** DuckDB, SQL, pandas, Matplotlib, Seaborn, Plotly, Streamlit, Jupyter

**SQL techniques used:** `UNNEST` and `string_split` to split a multi-value column into rows, `CORR()` for correlation, `HAVING` for sample-size guards, `FILTER` for conditional counts, and parameterised queries.

## Run it on your machine

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Get the data in one of two ways:
- Run `python download_data.py` (needs a Kaggle API token), or
- Download [the dataset](https://www.kaggle.com/datasets/shrutimehta/zomato-restaurants-data) and put `zomato.csv` and `Country-Code.xlsx` in a `data/` folder.

Then run `jupyter notebook notebooks/analysis.ipynb` or `streamlit run app.py`.

---

## What I'd do next

- Convert all costs to one currency so price can be compared globally
- Add a cuisine-by-city view
- Test whether the price tier effect holds inside each city
- Model rating with the features above and check which matter most

---

## About me

**Katika Imran** is a Computer Science (Data Science) graduate who enjoys turning messy data into clear answers. Skills: Python, SQL, Pandas,Numpy, Power BI, Tableau.

📫 GitHub: `https://github.com/imran3349` · LinkedIn: `https://www.linkedin.com/in/katikaimran/`
