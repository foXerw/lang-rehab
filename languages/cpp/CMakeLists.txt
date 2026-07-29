cmake_minimum_required(VERSION 3.20)
project(lang_rehab_cpp CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Vendored doctest single header (interface include dir).
add_library(doctest INTERFACE)
target_include_directories(doctest INTERFACE ${CMAKE_CURRENT_SOURCE_DIR}/third_party/doctest)

enable_testing()

# Warning flags for GCC/Clang only; MSVC ignores (tolerant).
set(LR_WARN $<$<CXX_COMPILER_ID:GNU,Clang>:-Wall;-Wextra;-Wpedantic>)

file(GLOB LR_LESSON_DIRS RELATIVE ${CMAKE_CURRENT_SOURCE_DIR} CONFIGURE_DEPENDS "lessons/*")
foreach(dir ${LR_LESSON_DIRS})
    set(src ${CMAKE_CURRENT_SOURCE_DIR}/${dir})
    if(EXISTS ${src}/test.cpp)
        add_executable(${dir}_test ${src}/test.cpp)
        target_include_directories(${dir}_test PRIVATE ${src})
        target_link_libraries(${dir}_test PRIVATE doctest)
        target_compile_options(${dir}_test PRIVATE ${LR_WARN})
        add_test(NAME ${dir} COMMAND ${dir}_test)
    endif()
    if(EXISTS ${src}/example.cpp)
        add_executable(${dir}_example ${src}/example.cpp)
        target_include_directories(${dir}_example PRIVATE ${src})
        target_compile_options(${dir}_example PRIVATE ${LR_WARN})
    endif()
endforeach()
