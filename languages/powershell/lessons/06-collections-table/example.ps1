function Get-Setting {
    param([hashtable]$Map, [string]$Key, $Fallback)

    if ($Map.ContainsKey($Key)) { return $Map[$Key] }
    return $Fallback
}
