cmake_minimum_required(VERSION 3.10.2)
project(sailorr1pro_description)

find_package(ament_cmake REQUIRED)

install(DIRECTORY config launch meshes urdf
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
