import streamlit as st
import pymysql

st.title("고객별 주문 조회")

password = st.sidebar.text_input("MySQL 비밀번호", type="password")
name = st.text_input("고객 이름", "박지성")

if st.button("검색"):
    db = pymysql.connect(
        host="192.168.252.2",
        user="student",
        password=password,
        database="madang",
        charset="utf8mb4"
    )

    cursor = db.cursor(pymysql.cursors.DictCursor)
    sql = """
        SELECT o.orderid AS 주문번호, c.name AS 고객명,
               b.bookname AS 도서명, o.saleprice AS 판매가격,
               o.orderdate AS 주문일
        FROM Orders o
        JOIN Customer c ON o.custid = c.custid
        JOIN Book b ON o.bookid = b.bookid
        WHERE c.name = %s
        ORDER BY o.orderid
    """
    cursor.execute(sql, (name.strip(),))
    rows = cursor.fetchall()
    cursor.close()
    db.close()

    if rows:
        st.table(rows)
    else:
        st.write("주문 내역이 없습니다.")