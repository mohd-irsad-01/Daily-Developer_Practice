SELECT 
    empno,
    ename,
    job,
    deptno,
    sal
FROM EMP
WHERE SAL > (
    SELECT AVG(SAL)
    FROM EMP
)
ORDER BY SAL DESC;
