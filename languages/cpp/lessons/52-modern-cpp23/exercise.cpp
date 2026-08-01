// 动手练习：补完 greet，让 test.cpp 通过。不要改签名。
//
// 概念说明（README 详述）：
// C++23 的 std::expected<T,E> 是 optional 的升级版——
// 成功时携带值 T，失败时携带错误 E（比 optional 的"有/无"信息更丰富）。
//
// 本课用 std::optional 作等价练习（expected 需 /std:c++latest）。
// 等价的 expected 写法会是：
//   std::expected<std::string, std::string> greet(bool ok) {
//       if (ok) return "hello";
//       return std::unexpected("error");
//   }

#include <optional>
#include <string>

std::optional<std::string> greet(bool ok) {
    // TODO: if (ok) return "hello"; return std::nullopt;
    return std::nullopt;   // 占位
}
