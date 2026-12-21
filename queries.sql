-- 1. Which devices need repair?
SELECT device_id, device_type, assigned_to FROM devices WHERE status = 'Repair';

-- 2. Which devices are spare and can be lent out?
SELECT device_id, device_type, assigned_to FROM devices WHERE status = 'Spare';

-- 3. How many devices of each type are there?
SELECT device_type, COUNT(*) AS total FROM devices GROUP BY device_type ORDER BY total DESC;
