interface Config { port: number; tls: boolean }

export function update(base: Readonly<Config>, patch: Partial<Config>): Config {
  return { ...base, ...patch };
}
