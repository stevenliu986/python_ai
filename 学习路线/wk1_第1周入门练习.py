"""
第 1 周入门练习（对应学习路线 2.1 开发环境 + 2.2 基础语法前半部分）
    考察：print、变量与赋值、基本数据类型（int/float/str/bool）、
    input() 与类型转换、算术/比较/逻辑运算符、f-string、字符串常用方法。
    用法：在每题下方的空行处写出你的解答，写完运行验证：
        python wk1_第1周入门练习.py
    提示：本文件只出题不给答案。卡住时先查 基本概念/1.数据类型 里的对应示例。
"""

# ============================================================
# 说明：每道题前面附有 📖 知识点速查，卡住时看该题正上方的解释即可。
# ============================================================
# 第一部分： print 与变量
# ============================================================

# 1. 输出 Hello, World!。用 print() 在控制台输出这句话。
print("Hello, World!")


# 📖 type(x)
#     返回 x 的类型。例：type(1)  →  <class 'int'>
#     常见类型：int（整数）/ float（浮点数）/ str（字符串）/ bool（布尔值）/ NoneType。
#
# 2. 定义变量。创建变量 name（值为你的名字，字符串）、age（整数）、
#    height（浮点数）、is_student（布尔值），分别用 type() 打印它们的类型。
name = "John"
age = 23
height = 1.735
is_student = True
print(type(name))
print(type(age))
print(type(height))
print(type(is_student))

# 3. 多重赋值。给定 x = 1、y = 2，用一条赋值语句同时交换 x 和 y 的值，
#    然后打印 x 和 y。
x, y = 1, 2
x, y = y, x
print(x, y)


# 4. 变量命名。下面三个变量名哪些不符合 PEP 8 命名规范？把不合规的改成合规的，
#    并在注释里说明原因：
#    myName = "Alice"
#    _count = 0
#    2nd-place = "second"
#   # myName 不符合规范，应该改为 my_name（PEP 8 建议使用小写字母和下划线）
#   # 2nd-place 不符合规范，变量名不能以数字开头，应该改为 second_place
#   _count变量名是符合规范的，因为它以下划线开头，通常用于表示私有变量。
my_name = "Alice"
second_place = "second"

# 📖 print(*values, sep=" ", end="\n")
#     输出值到控制台；sep 是多个值之间的分隔符，end 是输出完后面跟的内容。
#     例：print("a", "b", sep="-")  →  a-b
#
# 5. print 参数。用 print() 把 "Python" "is" "fun" 输出在同一行（用空格分隔）；
#    再用 sep="-" 参数输出 2026、12、16 三个值，用短横线连接；
#    最后用 end="" 让两次 print 的输出连在同一行。
print("Python", "is", "fun", end="")
print(2026, 12, 16, sep="-")

# 6. 转义字符。用 print() 输出以下内容并观察结果：
#    「第一行」和「第二行」分两行显示（用 \n）；
#    名字和年龄之间用制表符隔开（用 \t）；
#    输出 他说：「你好」（用 \" 处理引号）。
print("第一行\n第二行")
print("name\tage")
print('hey says: "hello!"')

# ============================================================
# 第二部分： 数据类型与类型转换
# ============================================================

# 7. 认识类型。分别写出下面每个值的类型（先写在注释里，再运行验证）：
#    42、3.14、"42"、True、None
# 42 - int, 3.14 - float, '42' - str, True - bool, None - NoneType


# 📖 类型转换：int(x) / float(x) / str(x) / bool(x)
#     转整数 / 转浮点数 / 转字符串 / 转布尔值。
#     注意：int("3.9") 报错（字符串不能直接转，要先 float 再 int）；
#     int(3.9) 不报错（直接截断小数部分）。
# 📖 round(x, n)
#     四舍五入保留 n 位小数；round(x) 不写 n 时返回整数。
#
# 8. 字符串转数字。给定 s = "100"，用 int() 转成整数后加 1 并打印结果；
#    再给定 pi_str = "3.14159"，用 float() 转换后用 round() 保留两位小数打印。
s = "100"
print(int(s) + 1)
pi_str = "3.14159"
print(round(float(pi_str), 2))


# 9. 数字转字符串。给定 age = 18，尝试执行 print("我今年" + age) 观察报错，
#     然后用两种方法修复：str() 转换，以及 f-string。
age = 18
# print("我今年" + age)  # TypeError: can only concatenate str (not "int") to str
print("我今年" + str(age))
print(f"我今年{age}岁")


# 10. int() 的截断行为。先预测 int(3.9) 和 int("3.9") 的结果哪个会报错，
#     写代码验证，并在注释里记下结论。
print(int(3.9))  # 输出 3
# print(int("3.9"))  # 会报错，因为字符串 "3.9" 不能直接转换为整数，需要先转换为浮点数再转换为整数。


# 11. 复合赋值运算符。给定 n = 10，依次执行 n += 5、n -= 3、n *= 2、
#     n //= 4、n %= 3，每步打印 n 的值。先预测最终结果，再运行验证。
n = 10
n += 5
print(n)  # 15
n -= 3
print(n)  # 12
n *= 2
print(n)  # 24
n //= 4
print(n)  # 6
n %= 3
print(n)  # 0

# 📖 abs(x)
#     绝对值。（round(x, n) 用法见第 8 题前的速查）
#
# 12. round 与 abs。给定 x = 3.14159、y = -7，
#     用 round() 分别把 x 保留 1 位、2 位、3 位小数；用 abs() 求 y 的绝对值；
#     打印所有结果，并观察 round() 不写第二个参数时的行为。
x, y = 3.14159, -7
print(round(x, 1))
print(round(x, 2))
print(round(x, 3))
print(round(x))
print(abs(y))

# ============================================================
# 第三部分： 运算符
# ============================================================

# 13. 算术运算符。给定 a = 17、b = 5，计算并打印：和、差、积、真除（/）、
#     整除（//）、取余（%）、幂（**），并写出每条对应的表达式。
a, b = 17, 5
result1 = a + b
result2 = a - b
result3 = a * b
result4 = a / b
result5 = a // b
result6 = a % b
result7 = a**b
print(result1)
print(result2)
print(result3)
print(result4)
print(result5)
print(result6)
print(result7)

# 14. 比较与逻辑。给定 score = 85，写一个表达式判断「score 大于等于 60 且小于 90」，
#     打印结果；再写一个表达式判断「score 小于 60 或大于 90」。
score = 85
result8 = score >= 60 and score < 90
print(result8)
result9 = score < 60 or score > 90
print(result9)

# 15. 成员运算符。给定 word = "python"，用 in 判断 "py" 和 "java" 是否在 word 中，
#     分别打印 True/False。
word = "python"
print("py" in word)
print("java" in word)

# 16. 链式比较与奇偶。给定 n = 7：
#     用一条链式比较表达式判断 n 是否在 1 到 10 之间（如 1 < n < 10）；
#     用 % 判断 n 是偶数还是奇数，打印判断结果。
n1 = 7
result10 = 1 < n1 < 10
result11 = n1 % 2 == 0
if result10:
    print(f"{n1} 在 1 到 10 之间")
else:
    print(f"{n1} 不在 1 到 10 之间")

if result11:
    print(f"{n1} 是偶数")
else:
    print(f"{n1} 是奇数")


# ============================================================
# 第四部分： input() 与 f-string
# ============================================================

# 17. 交互输入。用 input() 让用户输入名字，存入变量 name，
#     然后打印「你好, {name}!」。运行程序，输入自己的名字验证。
name = input("请输入名字")
print(f"你好, {name}!")

# 18. 输入并计算。用 input() 分别获取两个数字的输入（注意：input 返回的都是字符串），
#     转成 int 后计算它们的和、差、积、商并打印。
input_num1 = int(input("请输入第一个数字"))
input_num2 = int(input("请输入第二个数字"))
result12 = input_num1 + input_num2
result13 = input_num1 - input_num2
result14 = input_num1 * input_num2
result15 = input_num1 / input_num2
print(result12)
print(result13)
print(result14)
print(result15)

# 19. 简易 BMI 计算。用 input() 获取体重（kg，转 float）和身高（cm，转 float），
#     计算 BMI = 体重 / (身高/100) ** 2，用 f-string 输出：
#     「你的 BMI 是 22.35」（保留两位小数）。
weight = float(input("请输入你的体重(KG)"))
height = float(input("请输入你的身高(CM)"))
print(f"你的 BMI 是 {weight / (height /100)**2:.2f}")

# 20. 温度换算。用 input() 获取一个摄氏温度（转 float），
#     按公式 华氏度 = 摄氏温度 * 9 / 5 + 32 换算，
#     用 f-string 输出「25.0°C 等于 77.0°F」（保留一位小数）。
temp_degree = float(input("请输入摄氏温度"))
print(f"{temp_degree}°C 等于{temp_degree *9/5 +32:.1f}°F")

# ============================================================
# 第五部分： 字符串常用方法（预习，第 2 周会深入）
# ============================================================

# 📖 upper() / lower() / title()
#     全大写 / 全小写 / 每个单词首字母大写。
#     字符串是不可变的：这些方法都返回新字符串，原字符串不变。
# 📖 strip() / lstrip(ch) / rstrip(ch)
#     去掉首尾空白（或指定字符 ch）/ 只去左侧 / 只去右侧。
#
# 21. 大小写与去除空格。给定 s = "  Hello World  "，
#     分别打印：去首尾空格后的结果、全大写、全小写、首字母大写（title 方法）。
#     观察原字符串 s 有没有被改变（提示：字符串是不可变的）。
s = "  Hello World  "
s1 = s.upper()
s2 = s.lower()
s3 = s.title()
s4 = s.strip()
s5 = s.lstrip()
s6 = s.rstrip()
print(s1)
print(s2)
print(s3)
print(s4)
print(s5)
print(s6)

# 📖 len(x)
#     字符串的长度（字符个数）。
#
# 22. 长度与拼接。给定 a = "Py"、b = "thon"，打印 a + b 的结果，
#     再用 len() 打印拼接后字符串的长度。
a = "Py"
b = "thon"
print(a + b)
print(len(a + b))

# 📖 split(sep)
#     按 sep 切分字符串，返回列表；sep 省略时按任意空白切分。
#     例："a-b".split("-")  →  ['a', 'b']
#
# 23. 综合小练习。用 input() 输入你的生日（如 "2000-01-15"），
#     用 split("-") 拆成年、月、日三部分（预习：split 返回的是列表），
#     分别打印年、月、日。
birthday = input("DOB")
birth_date = birthday.split("-")
print(birth_date[0])
print(birth_date[1])
print(birth_date[2])

# 📖 replace(old, new)
#     把字符串中所有的 old 替换成 new，返回新字符串。
# 📖 count(sub)
#     统计 sub 出现的次数，返回整数。
#
# 24. replace 与 count。给定 s = "apple apple banana"：
#     用 replace() 把其中所有的 "apple" 替换成 "orange" 并打印；
#     用 count() 统计原字符串中 "ap" 出现的次数；
#     用 len() 打印字符串长度。
s7 = "apple apple banana"
s8 = s7.replace("apple", "orange")
print(s8)
print(s7.count("ap"))
print(len(s7))
print(len(s8))

# 25. strip 家族。给定 s = "---hello---"，
#     分别用 lstrip("-")、rstrip("-")、strip("-") 去掉横杠，打印三个结果；
#     观察 lstrip 和 rstrip 各自只处理哪一侧。
s9 = "---hello---"
s10 = s9.lstrip("-")
s11 = s9.rstrip("-")
s12 = s9.strip("-")
print(s10)
print(s11)
print(s12)


# ============================================================
# 第六部分： 综合练习
# ============================================================

# 26. 类型判断。给定 a = "123"、b = 123、c = 12.3，
#     用 type() 打印它们的类型；再计算 int(a) + b 并打印；
#     最后在注释里解释为什么 "123" + 123 会报错。
a = "123"
b = 123
c = 12.3
print(type(a))
print(type(b))
print(type(c))
print(int(a) + b)
# "123" + 123报错的原因是不同类型的变量不能进行算术运算

# 27. 字符串重复。给定 s = "ab"，用 * 运算符把它重复 3 次并打印；
#     用 len() 验证结果长度；先预测 s * 0 和 s * -1 的结果，再运行验证。
s13 = "ab"
print(s13 * 3)
print(len(s13 * 3))
# s * 0 和 s * -1会打印''(空字符串)

# 28. 名片生成。用 input() 依次获取姓名、年龄、城市，
#     用 f-string 输出三行名片：
#     姓名：Alice
#     年龄：25
#     城市：北京
name = input("请输入姓名")
age = input("请输入年龄")
city = input("请输入城市")
print(f"姓名：{name}\n年龄：{age}\n城市：{city}")


# 29. 找错题。下面的代码想输出 15，但有 3 处问题
#     （命名不规范、类型错误、结果不对），全部找出来并修正：
#     TotalPrice = "5"
#     Count = 3
#     Total = TotalPrice * Count
#     print(Total)
total_price = 5
count = 3
total = total_price * count
print(total)

# ============================================================
# 周末项目：购物小票生成器
#     要求：用 input() 获取商品名、单价（转 float）、数量（转 int），
#     计算总价，用 f-string 输出小票：
#         商品：苹果
#         单价：5.50 元
#         数量：3
#         总价：16.50 元
#     挑战：把单价和总价都保留两位小数；想想为什么不能用字符串拼接直接算总价。
# ============================================================
product_name = input("请输入商品名称：")
produce_price = float(input("请输入商品单价："))
amount = int(input("请输入商品数量："))
print(
    f"商品：{product_name}\n单价：{produce_price:.2f}元\n数量：{amount}\n总价：{produce_price *amount:.2f}元"
)

# ============================================================
# 自测清单（全部完成后逐项打勾）：
# [x] 能解释 REPL 和脚本执行的区别
# [x] 能说出 int / float / str / bool 四种类型
# [x] 知道 input() 的返回值永远是字符串
# [x] 能区分 / 和 // 的结果差异
# [x] 能用 f-string 保留两位小数
# [x] 会用 print 的 sep / end 参数
# [x] 会用 replace / count / strip 处理字符串
# [x] 本文件 29 题全部独立完成
# [x] 周末项目完成
