import sqlite3
from pathlib import Path

import streamlit as st

st.title("고객별 주문 조회")

name = st.text_input("고객 이름", "박지성")

if st.button("검색"):
    db_path = Path(__file__).with_name("madang.db")

    if not db_path.exists():
        st.error("madang.db 파일을 함께 올려주세요.")
        st.stop()

    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row

    sql = """
        SELECT o.orderid AS 주문번호,
               c.name AS 고객명,
               b.bookname AS 도서명,
               o.saleprice AS 판매가격,
               o.orderdate AS 주문일
        FROM Orders o
        JOIN Customer c ON o.custid = c.custid
        JOIN Book b ON o.bookid = b.bookid
        WHERE c.name = ?
        ORDER BY o.orderid
    """

    try:
        rows = db.execute(sql, (name.strip(),)).fetchall()
    finally:
        db.close()

    if rows:
        st.table([dict(row) for row in rows])
    else:
        st.write("주문 내역이 없습니다.")