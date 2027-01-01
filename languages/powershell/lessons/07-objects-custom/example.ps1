function New-Usage {
    param([string]$Name, [int]$Total, [int]$Used)

    [pscustomobject]@{
        Name = $Name
        Used = $Used
        Free = $Total - $Used
    }
}
