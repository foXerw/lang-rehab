type Result<T> = { ok: true; value: T } | { ok: false; error: string };

export function mapResult<T, U>(r: Result<T>, fn: (v: T) => U): Result<U> {
  // TODO
  throw new Error("尚未实现");
}
