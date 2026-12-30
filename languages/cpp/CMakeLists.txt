cmake_minimum_required(VERSION 3.20)
project(lang_rehab_cpp CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Vendored doctest single header (interface include dir).
add_library(doctest INTERFACE)
target_include_directories(doctest INTERFACE ${CMAKE_CURRENT_SOURCE_DIR}/third_party/doctest)

enable_testing()
if(MSVC)
    add_compile_options(/utf-8)
endif()

# Warning flags for GCC/Clang only; MSVC ignores (tolerant).
set(LR_WARN $<$<CXX_COMPILER_ID:GNU,Clang>:-Wall;-Wextra;-Wpedantic>)

file(GLOB LR_LESSON_DIRS RELATIVE ${CMAKE_CURRENT_SOURCE_DIR} CONFIGURE_DEPENDS "lessons/*")
foreach(dir ${LR_LESSON_DIRS})
    set(src ${CMAKE_CURRENT_SOURCE_DIR}/${dir})
    # `dir` is "lessons/<name>"; use the basename for target/test names
    # (target names may not contain "/").
    get_filename_component(name ${dir} NAME)
    if(EXISTS ${src}/test.cpp)
        add_executable(${name}_test ${src}/test.cpp)
        target_include_directories(${name}_test PRIVATE ${src})
        target_link_libraries(${name}_test PRIVATE doctest)
        target_compile_options(${name}_test PRIVATE ${LR_WARN})
        add_test(NAME ${name} COMMAND ${name}_test)
        set_tests_properties(${name} PROPERTIES TIMEOUT 15)
    endif()
    if(EXISTS ${src}/example.cpp)
        add_executable(${name}_example ${src}/example.cpp)
        target_include_directories(${name}_example PRIVATE ${src})
        target_compile_options(${name}_example PRIVATE ${LR_WARN})
    endif()
endforeach()
