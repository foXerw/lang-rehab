function Add-Label {
    param([Parameter(ValueFromPipeline)][string]$Text, [string]$Prefix)

    process {
        "$Prefix$Text"
    }
}
