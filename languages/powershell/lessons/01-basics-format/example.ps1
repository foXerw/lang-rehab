function Format-Ticket {
    param([int]$Number, [string]$Prefix = 'JOB')

    '{0}-{1:D4}' -f $Prefix, $Number
}
