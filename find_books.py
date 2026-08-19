import easygui

def search_book():
    choice = easygui.buttonbox("请选择查询方式", "图书查询", ["按编号查询", "按书名查询"])
    if choice is None:
        return
    # 文件名称统一 books.txt，分隔符逗号
    try:
        with open("books.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        easygui.msgbox("图书文件不存在，请先添加图书！", "错误")
        return

    result_list = []
    if choice == "按编号查询":
        book_id = easygui.enterbox("请输入图书编号：", "编号查询")
        if not book_id:
            return
        for line in lines:
            line = line.strip()
            if not line:
                continue
            bid, name, author, stock = line.split(",")
            if bid == book_id.strip():
                info = f"编号：{bid}\n书名：{name}\n作者：{author}\n库存：{stock} 本"
                result_list.append(info)
                break

    elif choice == "按书名查询":
        keyword = easygui.enterbox("输入书名关键字：", "书名模糊查询")
        if not keyword:
            return
        for line in lines:
            line = line.strip()
            if not line:
                continue
            bid, name, author, stock = line.split(",")
            if keyword in name:
                info = f"编号:{bid} 《{name}》 作者:{author} 库存:{stock}本"
                result_list.append(info)

    if len(result_list) == 0:
        easygui.msgbox("没有找到匹配的图书", "查询结果")
    else:
        out_text = "\n\n".join(result_list)
        easygui.msgbox(out_text, "查询结果")