-- name: total_restaurants
SELECT COUNT(*) AS total
FROM restaurants_clean;

-- name: by_country
SELECT country_name, COUNT(*) AS restaurants
FROM restaurants_clean
GROUP BY country_name
ORDER BY restaurants DESC;

-- name: top_cities
SELECT city, country_name, COUNT(*) AS restaurants
FROM restaurants_clean
GROUP BY city, country_name
ORDER BY restaurants DESC
LIMIT 20;

-- name: cuisine_popular
SELECT TRIM(cuisine) AS cuisine,
       COUNT(*) AS restaurants,
       ROUND(AVG(rating), 2) AS avg_rating
FROM (
    SELECT rating, UNNEST(string_split(cuisines, ',')) AS cuisine
    FROM restaurants_clean
    WHERE rating > 0 AND cuisines IS NOT NULL
)
GROUP BY 1
HAVING COUNT(*) >= $min_count
ORDER BY restaurants DESC
LIMIT 25;

-- name: cuisine_rated
SELECT TRIM(cuisine) AS cuisine,
       COUNT(*) AS restaurants,
       ROUND(AVG(rating), 2) AS avg_rating
FROM (
    SELECT rating, UNNEST(string_split(cuisines, ',')) AS cuisine
    FROM restaurants_clean
    WHERE rating > 0 AND cuisines IS NOT NULL
)
GROUP BY 1
HAVING COUNT(*) >= $min_count
ORDER BY avg_rating DESC
LIMIT 25;

-- name: price_correlation
SELECT ROUND(CORR(cost_for_two, rating), 3) AS corr_raw_cost,
       ROUND(CORR(price_tier, rating), 3)   AS corr_price_tier
FROM restaurants_clean
WHERE rating > 0;

-- name: rating_by_tier
SELECT price_tier,
       COUNT(*) AS restaurants,
       ROUND(AVG(rating), 2) AS avg_rating
FROM restaurants_clean
WHERE rating > 0
GROUP BY price_tier
ORDER BY price_tier;

-- name: delivery_effect
SELECT has_online_delivery,
       COUNT(*) AS restaurant_count,
       ROUND(AVG(rating), 2) AS avg_rating,
       ROUND(AVG(votes), 1) AS avg_votes
FROM restaurants_clean
WHERE rating > 0
GROUP BY 1
ORDER BY 1;

-- name: booking_effect
SELECT has_table_booking,
       COUNT(*) AS restaurant_count,
       ROUND(AVG(rating), 2) AS avg_rating,
       ROUND(AVG(cost_for_two), 2) AS avg_cost_for_two
FROM restaurants_clean
WHERE rating > 0
GROUP BY 1
ORDER BY 1 DESC;

-- name: best_value
SELECT name AS restaurant_name, city, cuisines, cost_for_two, rating,
       ROUND(rating / cost_for_two * 100, 2) AS value_score
FROM restaurants_clean
WHERE country_name = 'India'
  AND rating >= 4.0
  AND cost_for_two > 0
  AND votes >= $min_votes
ORDER BY value_score DESC
LIMIT 10;

-- name: cities_list
SELECT DISTINCT city
FROM restaurants_clean
ORDER BY city;

-- name: explore
SELECT name AS restaurant_name, city, cuisines, cost_for_two,
       price_tier AS price_range, rating, votes
FROM restaurants_clean
WHERE ($city = 'All cities' OR city = $city)
  AND rating >= $min_rating
ORDER BY rating DESC, votes DESC
LIMIT 500;