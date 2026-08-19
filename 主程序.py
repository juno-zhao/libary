import easygui as g
import find_books as fb
import input_books as ib

while True:
    a = g.buttonbox("请选择功能", "图书管理系统", ["录入图书", "查询图书", "退出系统"])
    if a == "录入图书":
        ib.input_books()
    elif a == "查询图书":
        fb.search_book()
    elif a is None or a == "退出系统":
        break