SELECT ENAME, SAL,
        CASE 
            WHEN SAL >= 5000 THEN 'HIGH SALARY'
            WHEN SAL >= 3000 THEN 'MEDIUM SALARY'
            ELSE 'LOW SALARY' 
        END AS salary_category
FROM EMP
ORDER BY SAL DESC;
