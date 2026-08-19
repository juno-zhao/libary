import os
import easygui as g

def input_books():
    num_str = g.enterbox(title="书本信息录入", msg="请输入本次录入书本的数量")
    if num_str is None or num_str.strip()=="":
        return
    try:
        count = int(num_str)
    except ValueError:
        g.msgbox("请输入有效数字！")
        return

    # a 追加模式，不会覆盖旧数据；分隔符统一用逗号 ,
    f = open("books.txt", "a", encoding="utf-8")
    for i in range(count):
        book_id = g.enterbox(title="书本信息录入", msg="请输入书本编号")
        if book_id is None:
            continue
        book_name = g.enterbox(title="书本信息录入", msg="请输入书本名称")
        if book_name is None:
            continue
        book_writer = g.enterbox(title="书本信息录入", msg="请输入书本作者")
        if book_writer is None:
            continue
        num_text = g.enterbox(title="书本信息录入", msg="请输入书本数量")
        if num_text is None:
            continue
        try:
            book_number = int(num_text)
        except ValueError:
            g.msgbox("库存必须是数字，跳过本书")
            continue

        f.write(f"{book_id},{book_name},{book_writer},{book_number}\n")
    f.close()
    g.msgbox("录入完成！")