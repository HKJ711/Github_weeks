#字符串的相关操作
s1 = "  Hello world   "
s1.strip()  #"Hello world"
s1.lstrip()  #"Hello world   "
s1.rstrip()  #"  Hello world"

s2 = "*hello**"
s2.strip("*")  #"hello"
s2.strip("*h")  #"ello"

s3 = "a,b,c"
s3.split(",")  #['a','b','c']
s3.split(",",1)   #['a','b,c']最多分割一次

s4 = "a   b  c"
s4.split()  #['a','b','c']按空白分割

s5 = ("abcdefg")
s5.replace("def","ghi")

#txt文件的读写
f1 = open("D:/py测试/测试1.txt","r",encoding="utf-8")
#f1.read() #读全部
#f1.readline() #读一行
#f1.readlines() #都全部并生成列表，元素为每一行
#for line in f1:  #for循环遍历文件
#    print(line)
f1.close()
#with open("D:/py测试/测试2.txt","r",encoding="utf-8") as f: #with open可自动关闭文件
#    for line in f: print(line)

f2 = open("D:/py测试/测试5.txt","w",encoding="utf-8")
f2.write("adjfk")  #write会返回字符数

#异常
try:
    f3 = open("D:/py测试/测试6.txt","r",encoding="utf-8")
except Exception as e:
    print(e)
    print(type(e))
    f3 = open("D:/py测试/测试6.txt","w",encoding="utf-8")
else:  #没有异常时执行
    print("正常")
finally:  #有没有异常都执行
    f3.close()

