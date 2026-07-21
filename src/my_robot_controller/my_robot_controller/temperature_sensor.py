#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, Bool
import time


class TemperatureNode(Node):
    """
    Симулятор датчика температуры робота.
    """
    
    def __init__(self):
        super().__init__('temperature_node')
        
        # Начальные параметры
        self.temperature_level = 25.0
        self.is_robot_moving = False
        
        # Publisher для уровня температуры
        self.temperature_publisher = self.create_publisher(
            Float32,
            '/temperature',
            10
        )
        
        # Subscriber для состояния моторов
        self.motor_subscriber = self.create_subscription(
            Bool,
            '/motor_state',
            self.motor_state_callback,
            10
        )
        
        # Таймер для изменения температуры (каждые 2 секунды)
        self.timer = self.create_timer(2.0, self.update_temperature)
        
        self.get_logger().info('Temperature Node started - Initial temperature: 25°C')
    
    def motor_state_callback(self, msg):
        """
        Получаем информацию о состоянии моторов.
        """
        self.is_robot_moving = msg.data
        state = "MOVING" if self.is_robot_moving else "IDLE"
        self.get_logger().info(f'Motor state changed: {state} (is_robot_moving={self.is_robot_moving})')
    
    def update_temperature(self):
        """
        Обновление температуры.
        """
        self.get_logger().info(f'🔄 update_temperature called, moving={self.is_robot_moving}, temp_before={self.temperature_level:.1f}')
        
        # Проверяем, не превышена ли максимальная температура
        if self.temperature_level > 80.0:
            self.temperature_level = 80.0
            self.get_logger().error('High temperature! Robot shutdown.')
            return
        
        # Температура зависит от состояния моторов
        if self.is_robot_moving:
            self.temperature_level += 2.0  # +2°C при движении
            self.get_logger().warn(f'🔥 Temperature rises (moving): {self.temperature_level:.1f}°C')
        else:
            self.temperature_level -= 1.0  # -1°C в покое
            self.get_logger().info(f'❄️ Temperature falls (idle): {self.temperature_level:.1f}°C')
        
        # Ограничиваем температуру снизу (не ниже 25°C)
        if self.temperature_level < 25.0:
            self.temperature_level = 25.0
            self.get_logger().warn(f'⚠️ Temperature clamped to 25°C')
        
        # Публикуем текущий уровень
        msg = Float32()
        msg.data = self.temperature_level
        self.temperature_publisher.publish(msg)
        
        # Логи
        if self.temperature_level > 70.0:
            self.get_logger().warn(f'⚠️ High temperature: {self.temperature_level:.1f}°C')
        else:
            self.get_logger().info(f'🌡️ Temperature: {self.temperature_level:.1f}°C')


def main(args=None):
    rclpy.init(args=args)
    node = TemperatureNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()