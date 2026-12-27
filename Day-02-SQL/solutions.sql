SELECT DEPTNO, 
    COUNT(*) AS total_employees, 
        ROUND(AVG(SAL), 2) AS average_salary
FROM EMP
GROUP BY DEPTNO
HAVING COUNT(*) > 3
ORDER BY total_employees DESC;
