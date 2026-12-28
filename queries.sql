-- 1. Range of motion per finger across all sessions
SELECT finger, MIN(angle) AS min_angle, MAX(angle) AS max_angle,
       MAX(angle) - MIN(angle) AS range_of_motion
FROM frames
GROUP BY finger
ORDER BY range_of_motion DESC;

-- 2. Average angle per finger per session
SELECT s.id AS session, s.notes, f.finger, ROUND(AVG(f.angle), 1) AS avg_angle
FROM sessions s
JOIN frames f ON f.session_id = s.id
GROUP BY s.id, f.finger;

-- 3. Percent of time each finger spent bent past 90
SELECT finger, ROUND(100.0 * SUM(angle > 90) / COUNT(*), 1) AS pct_time_bent
FROM frames
GROUP BY finger;

-- 4. Average angle only while the finger is bent past 90
SELECT finger, ROUND(AVG(angle), 1) AS avg_when_bent, COUNT(*) AS frames
FROM frames
WHERE angle > 90
GROUP BY finger;

-- 5. Fingers whose average is above the overall average of all fingers
SELECT finger, ROUND(AVG(angle), 1) AS avg_angle
FROM frames
GROUP BY finger
HAVING AVG(angle) > (SELECT AVG(angle) FROM frames);

-- 6. Session comparison: duration, frame count, and overall range
SELECT s.id AS session, s.notes, ROUND(MAX(f.ts), 1) AS duration_s,
       COUNT(*) AS frame_count, MAX(f.angle) - MIN(f.angle) AS overall_range
FROM sessions s
JOIN frames f ON f.session_id = s.id
GROUP BY s.id;

-- 7. Most active finger in each session (largest range of motion)
SELECT session_id, finger, MAX(angle) - MIN(angle) AS range_of_motion
FROM frames
GROUP BY session_id, finger
ORDER BY session_id, range_of_motion DESC;

-- 8. Average angle per second in the most recent session
SELECT CAST(ts AS INTEGER) AS second, finger, ROUND(AVG(angle), 1) AS avg_angle
FROM frames
WHERE session_id = (SELECT MAX(id) FROM sessions)
GROUP BY second, finger;