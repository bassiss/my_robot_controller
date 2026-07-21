#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class Car(Node):
    """
    Узел-подписчик, который получает новости светофора.
    """
    
    def __init__(self):
        super().__init__('car')
        
        # Создаём Subscriber
        self.subscriber_ = self.create_subscription(
            String,                    # тип сообщения
            'traffic_light',              # имя топика
            self.callback_traffic_light,        # функция обработки
            10                         # размер очереди
        )
        
        self.get_logger().info('Car готов принимать новости!')
    
    def callback_traffic_light(self, msg):
        """
        Эта функция вызывается при получении каждого сообщения.
        """
        if msg.data == "RED":
            self.get_logger().info(f'Остановка!')
        if msg.data == "YELLOW":
            self.get_logger().info(f'Замедляюсь...')
        if msg.data == "GREEN":
            self.get_logger().info(f'Еду!')


def main(args=None):
    rclpy.init(args=args)
    node = Car()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()