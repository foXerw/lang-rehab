interface Config { port: number; tls: boolean }

export function update(base: Readonly<Config>, patch: Partial<Config>): Config {
  // TODO
  throw new Error("尚未实现");
}
