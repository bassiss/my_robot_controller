#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String  # Импортируем тип сообщения
from random import randint


class TrafficLightStation(Node):
    """
    Узел-издатель, который публикует цвет светофора.
    """
    
    def __init__(self):
        super().__init__('traffic_light_station')
        
        self.COLORS = ["RED", "YELLOW", "GREEN"]
        # Создаём Publisher
        self.publisher_ = self.create_publisher(
            String,           # тип сообщения
            'traffic_light',     # имя топика
            10                # размер очереди
        )
        
        # Таймер для публикации каждые 0.5 секунды
        self.timer = self.create_timer(3, self.publish_traffic_light)
        
        # Счётчик сообщений
        self.counter = 0
        
        self.get_logger().info('Traffic Light Station запущена!')
    
    def publish_traffic_light(self):
        """
        Функция публикации цвета светофора.
        """
        # Создаём сообщение
        msg = String()
        msg.data = self.COLORS[self.counter % 3]
        
        # Публикуем сообщение
        self.publisher_.publish(msg)
        
        # Выводим в лог
        self.get_logger().info(f'Цвет светофора: "{msg.data}"')
        
        self.counter += 1


def main(args=None):
    rclpy.init(args=args)
    node = TrafficLightStation()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()