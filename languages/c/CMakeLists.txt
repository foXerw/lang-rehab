cmake_minimum_required(VERSION 3.20)
project(lang_rehab_c LANGUAGES C)

set(CMAKE_C_STANDARD 17)
set(CMAKE_C_STANDARD_REQUIRED ON)
set(CMAKE_C_EXTENSIONS OFF)
# Use one executable path for single- and multi-configuration generators.
set(CMAKE_RUNTIME_OUTPUT_DIRECTORY "$<1:${CMAKE_BINARY_DIR}>")
if(MSVC)
    add_compile_options(/utf-8)
endif()

file(GLOB tests CONFIGURE_DEPENDS "lessons/*/test.c")
foreach(test IN LISTS tests)
    get_filename_component(dir "${test}" DIRECTORY)
    get_filename_component(name "${dir}" NAME)
    add_executable("${name}" "${test}")
endforeach()
