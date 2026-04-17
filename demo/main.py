from core.user import create_user
from core.order import create_order

def main():
    print("=== Python 小项目启动 ===")

    # 创建用户
    user = create_user("张三")
    print(user.info())

    # 创建订单
    order = create_order("ORDER_001", 99.0)
    print(order.show())

    print("=== 执行完成 ===")

if __name__ == "__main__":
    main()