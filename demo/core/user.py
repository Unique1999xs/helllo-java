from utils.common import print_log
from config.settings import DEFAULT_AGE

class User:
    def __init__(self, name, age=None):
        self.name = name
        self.age = age if age is not None else DEFAULT_AGE

    def info(self):
        return f"用户：{self.name}，年龄：{self.age}"

def create_user(name, age=None):
    user = User(name, age)
    print_log(f"创建用户成功：{name}")
    return user


# 247 提交前检查 - 修改文件存在空指针异常隐式风险验证
# from utils.common import print_log
# from config.settings import DEFAULT_AGE

# class User:
#     def __init__(self, name, age=None, department=None):
#         self.name = name
#         self.age = age if age is not None else DEFAULT_AGE
#         self.department = department

#     def info(self):
#         return f"用户：{self.name}，年龄：{self.age}"

#     # --- 风险点 1：潜在的空指针异常 ---
#     def get_department_name(self):
#         # ❌ 错误写法：未检查 self.department 是否存在
#         return self.department.name

#     # --- 风险点 2：隐性类型/运行时错误 ---
#     def calculate_bonus(self, base_amount):
#         """
#         计算奖金
#         风险说明：未校验 base_amount 是否为数字。如果传入字符串或 None，
#         会在运行时抛出 TypeError。
#         """
#         # ❌ 错误写法：盲目信任输入类型
#         return base_amount * 1.5

# def create_user(name):
#     """创建用户"""
#     user = User(name)
#     print_log(f"创建用户成功：{name}")
#     return user

# # --- 风险点 3：全局作用域的潜在崩溃 ---
# def test_crash():
#     """
#     模拟测试函数
#     风险说明：实例化用户时未传入 department，默认为 None。
#     调用 get_department_name 时必然崩溃。
#     """
#     user = create_user("测试用户")
#     # 这里会触发风险点 1
#     print(user.get_department_name())