# Smart Yard AGV Control System

ROS 2 Humble과 Python을 이용한 Smart Yard AGV 자동 운송 시스템 예제입니다.

## Environment
- Ubuntu 22.04
- ROS 2 Humble
- Python 3

## Packages
- smartyard_gayeon0501
- smartyard_gayeon0501_interfaces

## Main Features
- Publisher / Subscriber
- Custom Topic and Message Interface
- Service: SetLoad
- Action: Transport
- AGV Status Monitoring

## Build
```bash
cd ~/smart_yard_ws
colcon build
source install/setup.bash
```

## Executables
- agv_controller
- yard_monitor
- set_load_client
- transport_client
