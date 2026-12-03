cmake_minimum_required(VERSION 3.8)
project(smartyard_gayeon0501_interfaces)

find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)
find_package(action_msgs REQUIRED)

rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/AGVStatus.msg"
  "srv/SetLoad.srv"
  "action/Transport.action"
  DEPENDENCIES action_msgs
)

ament_export_dependencies(rosidl_default_runtime)

ament_package()
