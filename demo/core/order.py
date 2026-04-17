from utils.common import get_current_time

class Order:
    def __init__(self, order_id, amount):
        self.order_id = order_id
        self.amount = amount
        self.create_time = get_current_time()

    def show(self):
        return f"订单 {self.order_id} 金额：{self.amount}"

def create_order(order_id, amount):
    order = Order(order_id, amount)
    return order