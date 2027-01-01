interface Options { retries?: number | null }

export function retries(config?: Options): number {
  return config?.retries ?? 3;
}
