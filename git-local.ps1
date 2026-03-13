param(
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$GitArgs
)

$repoDir = "C:\Users\Sigeer\.codex\memories\astrbot_plugin_runtime_overrides_repo\.git"
$workTree = Split-Path -Parent $MyInvocation.MyCommand.Path

& git "--git-dir=$repoDir" "--work-tree=$workTree" @GitArgs
