
SELECT user_result.name AS results
FROM (
    SELECT
        u.user_id,
        u.name,
        COUNT(mr.rating) AS rating_count
    FROM Users u
    LEFT JOIN MovieRating mr
        ON u.user_id = mr.user_id
    GROUP BY u.user_id, u.name
    ORDER BY rating_count DESC, u.name ASC
    LIMIT 1
) AS user_result

UNION ALL

SELECT movie_result.title
FROM (
    SELECT
        m.movie_id,
        m.title,
        AVG(mr.rating) AS avg_rating
    FROM Movies m
    INNER JOIN MovieRating mr
        ON m.movie_id = mr.movie_id
    WHERE mr.created_at >= '2020-02-01'
      AND mr.created_at < '2020-03-01'
    GROUP BY m.movie_id, m.title
    ORDER BY avg_rating DESC, m.title ASC
    LIMIT 1
) AS movie_result;
