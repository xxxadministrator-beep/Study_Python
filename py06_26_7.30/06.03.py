from turtledemo.penrose import sun

#学生类
class Student:
    def __init__(self,name,Chinese,Math,English):
        self.name = name
        self.Chinese = Chinese
        self.Math = Math
        self.English = English
    def __str__(self) -> str:
        return f"姓名：{self.name} | 语文：{self.Chinese} | 数学：{self.Math} | 英语：{self.English} | 总分：{self.Chinese + self.Math + self.English}"
    def modify_score(self,Chinse = None,Math = None,English = None):  #修改学生成绩
        if Chinse != None:
            self.Chinese = Chinse
        if Math != None:
            self.Math = Math
        if English != None:
            self.English = English



class EduMangement:
    system_version = "1.2"
    system_name = "西南林业大学教务管理系统"
    def __init__(self):
        self.student_list = []  #记录学生信息
    def add_student(self):
        name          =    input("请输入学生的姓名：")
        Chinese_score =    int(input("请输入学生的语文成绩："))
        Math_score    =    int(input("请输入学生的数学成绩："))
        English_score =    int(input("请输入学生的英语成绩："))

        #判断学生的姓名是否存在，若存在就不能重复添加
        for i in self.student_list:
            if i.name == name:
                print("该学生已经存在，添加失败！")
                return  #阻止代码继续往下运行

            #判断成绩范围
        if 0 <= Chinese_score <= 150 and 0<= Math_score <= 150 and 0<= English_score <= 150:
            stu = Student(name,Chinese_score,Math_score,English_score)
            self.student_list.append(stu)
            print('学生信息添加成功')

        else:
            print("添加无效，学生成绩必须在0-150之间！")

    #修改学生信息
    def modify_score(self):
        name = input("请输入要修改的学生姓名")

        # 根据学生姓名找到学生信息
        for i in self.student_list:
            if i.name == name:
                print(f"当前的成绩：{i}")


                Chinese_score = int(input("请输入修改后的的语文成绩："))
                Math_score = int(input("请输入修改后的数学成绩："))
                English_score = int(input("请输入修改后的英语成绩："))
                # 判断成绩范围
                if 0 <= Chinese_score <= 150 and 0 <= Math_score <= 150 and 0 <= English_score <= 150:
                    i.modify_score("Chinese,Math,English")
                    print("成绩修改成功")
                    print(f"修改后的成绩:{i}")
                    return
                else:
                    print("添加无效，学生成绩必须在0-150之间！")
        print("未找到该学生，修改失败！")

    def delete_student(self):
        name = input("请输入要删除的学生姓名：")

        for i in self.student_list:
            if i.name == name:
                self.student_list.remove(i)
                print("学生信息删除成功")
                return
        print('未找到该学生，删除失败！')

    def query_student(self):
        name = input("请输入要查询的学生姓名：")
        for i in self.student_list:
            if i.name == name:
                print(f"学生信息：{i}")
                return
        print("未找到该学生！")

    #展示全部学生信息
    def list_student(self):
        for i in self.student_list:
            print(i)

    # 运行系统
    def run(self):
        print(f"欢迎使用{EduMangement.system_name}，版本号:{EduMangement.system_version}")

        while True:
            print()
            print("----------------------------------------------------------------")
            print("|1.添加学生 2.修改学生 3.删除学生 4.查询指定学生 5.查询所有学生 6.退出系统|")
            print("----------------------------------------------------------------")
            print( )

            choice = input("请输入1-6，选择要执行的操作：")
            match choice:
                case "1":  # 添加学生
                    self.add_student()
                case "2":  # 添加学生
                    self.modify_score()
                case "3":  # 删除学生
                    self.delete_student()
                case "4":
                    self.query_student()
                case "5":
                    self.list_student()
                case "6":
                    print("GoodBye!")
                    break
                case _ :
                    print("输入错误，请选择1-6之间的数字")


if __name__ == "__main__":
    edu_mangement = EduMangement()
    edu_mangement.run()
