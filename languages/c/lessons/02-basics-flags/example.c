int allows(unsigned flags, unsigned mask) {
    return (flags & mask) == mask;
}
