# RAII

## 学习目标
- 理解 **RAII**（Resource Acquisition Is Initialization）：把资源绑在对象生命期上——构造即获取、析构即释放。
- 靠**作用域**自动管理资源，无需手动释放。

## 精读

**核心**：在构造函数里获取资源（内存、文件、锁…），在析构函数里释放。对象出作用域时，编译器**保证**调用析构——即使中途 return / 抛异常。

```cpp
class Tracker {
public:
    Tracker()  { ++live_; }     // 获取：计数 +1
    ~Tracker() { --live_; }     // 释放：计数 -1
    static int live() { return live_; }
private:
    static int live_;
};

{
    Tracker a, b;
    Tracker::live();            // 2
}                              // a、b 出作用域 → 析构自动调用 → 0
```

**为什么重要**：把"配对操作"（open/close、lock/unlock、new/delete）交给对象生命期，就不会忘释放、不会因异常而泄漏。智能指针、锁守卫都是 RAII。

## 常见坑
- **析构不要抛异常**：析构期间抛异常会让"释放"未完成（且可能进程终止）。dtor 必须 `noexcept`（默认即是）。
- **多资源部分失败**：ctor 里获取第二个资源若抛异常，第一个需被回滚——优先用 RAII 成员（每个成员自己管理），避免裸操作。
- **裸指针不 RAII**：`int* p = new int;` 没有析构，忘了 `delete` 就泄漏——用智能指针。

## 动手
打开 `exercise.cpp`，按 `// TODO` 在 ctor/dtor 里增/减计数，然后：

```bash
python rehab.py run --lang cpp 25-resource-raii
```

测试变绿即掌握（体会出作用域时计数自动归零）。

## 延伸阅读
- [cppreference 语言参考](https://en.cppreference.com/w/cpp/memory)
- 本节引入标准：cpp98
- 下一节：右值引用与移动语义
