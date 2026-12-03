-- Strategy Builder KPIs (SQLite). Tables: users, events.
-- Each query starts with a "name" marker line so analysis.py can run them one by one.

-- name: funnel_overall
-- Sessions reaching each step, and step-to-step conversion
WITH steps AS (
  SELECT event_name, COUNT(DISTINCT session_id) AS sessions
  FROM events GROUP BY event_name
)
SELECT event_name, sessions,
       ROUND(100.0 * sessions / LAG(sessions) OVER (ORDER BY sessions DESC), 1) AS step_conv_pct,
       ROUND(100.0 * sessions / MAX(sessions) OVER (), 1) AS of_top_pct
FROM steps ORDER BY sessions DESC;

-- name: funnel_by_segment
SELECT u.segment, e.event_name, COUNT(DISTINCT e.session_id) AS sessions
FROM events e JOIN users u USING (user_id)
GROUP BY u.segment, e.event_name;

-- name: adoption_by_segment
-- Adoption = opened the builder at least once; activation = placed at least one strategy order
SELECT u.segment,
       COUNT(DISTINCT u.user_id) AS users,
       ROUND(100.0 * COUNT(DISTINCT CASE WHEN e.event_name = 'builder_open' THEN u.user_id END) / COUNT(DISTINCT u.user_id), 1) AS adoption_pct,
       ROUND(100.0 * COUNT(DISTINCT CASE WHEN e.event_name = 'order_placed' THEN u.user_id END) / COUNT(DISTINCT u.user_id), 1) AS activation_pct
FROM users u LEFT JOIN events e USING (user_id)
GROUP BY u.segment
UNION ALL
SELECT 'all', COUNT(DISTINCT u.user_id),
       ROUND(100.0 * COUNT(DISTINCT CASE WHEN e.event_name = 'builder_open' THEN u.user_id END) / COUNT(DISTINCT u.user_id), 1),
       ROUND(100.0 * COUNT(DISTINCT CASE WHEN e.event_name = 'order_placed' THEN u.user_id END) / COUNT(DISTINCT u.user_id), 1)
FROM users u LEFT JOIN events e USING (user_id);

-- name: template_vs_custom
-- Builder sessions that ended in an order, template vs. built from scratch
-- Compared within each segment, because experienced traders use templates less
WITH s AS (
  SELECT e.session_id, u.segment,
         MAX(CASE WHEN e.event_name = 'builder_open' THEN e.used_template END) AS used_template,
         MAX(e.event_name = 'order_placed') AS placed
  FROM events e JOIN users u USING (user_id)
  GROUP BY e.session_id
  HAVING MAX(e.event_name = 'builder_open') = 1
)
SELECT segment, CASE used_template WHEN 1 THEN 'template' ELSE 'custom' END AS start_type,
       COUNT(*) AS builder_sessions,
       ROUND(100.0 * SUM(placed) / COUNT(*), 1) AS builder_to_order_pct
FROM s GROUP BY segment, used_template ORDER BY segment, used_template;

-- name: margin_opportunity
-- Extra orders if late-margin sessions converted like sessions where margin was known up front
WITH s AS (
  SELECT e.session_id, u.segment, MAX(e.margin_shown_late) AS late,
         MAX(e.event_name = 'order_placed') AS placed
  FROM events e JOIN users u USING (user_id)
  GROUP BY e.session_id
  HAVING MAX(e.event_name = 'order_review') = 1
), r AS (
  SELECT segment,
         SUM(late) AS late_sessions,
         1.0 * SUM(CASE WHEN late = 1 THEN placed END) / SUM(late) AS late_rate,
         1.0 * SUM(CASE WHEN late = 0 THEN placed END) / SUM(1 - late) AS known_rate
  FROM s GROUP BY segment
)
SELECT segment, late_sessions,
       ROUND(late_sessions * (known_rate - late_rate)) AS extra_orders
FROM r
UNION ALL
SELECT 'all', SUM(late_sessions), ROUND(SUM(late_sessions * (known_rate - late_rate))) FROM r;

-- name: margin_timing
-- Review -> order conversion when required margin was first seen only at order review
WITH s AS (
  SELECT e.session_id, u.segment, MAX(e.margin_shown_late) AS late,
         MAX(e.event_name = 'order_placed') AS placed
  FROM events e JOIN users u USING (user_id)
  GROUP BY e.session_id
  HAVING MAX(e.event_name = 'order_review') = 1
)
SELECT segment, CASE late WHEN 1 THEN 'margin seen late' ELSE 'margin known' END AS margin_timing,
       COUNT(*) AS review_sessions,
       ROUND(100.0 * SUM(placed) / COUNT(*), 1) AS review_to_order_pct
FROM s GROUP BY segment, late ORDER BY segment, late;

-- name: repeat_use
-- Do users who placed a strategy order keep coming back to the builder?
WITH per_user AS (
  SELECT user_id,
         COUNT(DISTINCT CASE WHEN event_name = 'builder_open' THEN session_id END) AS builder_sessions,
         MAX(event_name = 'order_placed') AS activated
  FROM events GROUP BY user_id
  HAVING MAX(event_name = 'builder_open') = 1
)
SELECT CASE activated WHEN 1 THEN 'placed a strategy order' ELSE 'never placed' END AS user_group,
       COUNT(*) AS users,
       ROUND(AVG(builder_sessions), 2) AS avg_builder_sessions,
       ROUND(100.0 * SUM(builder_sessions >= 3) / COUNT(*), 1) AS used_3plus_times_pct
FROM per_user GROUP BY activated;
