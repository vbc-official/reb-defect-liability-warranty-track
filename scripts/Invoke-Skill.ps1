<#
.SYNOPSIS
PowerShell runner for standalone skill repository reb-defect-liability-warranty-track.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/reb-defect-liability-warranty-track'
)

$ErrorActionPreference = 'Stop'
$SkillId = '348'
$SkillSlug = 'reb-defect-liability-warranty-track'
$RepoUrl = 'https://github.com/vbc-official/reb-defect-liability-warranty-track.git'

$RequiredInputs = @(
    @{ Field = 'Biên bản nghiệm thu bàn giao công trình'; Detail = 'Ngày nghiệm thu đưa công trình vào sử dụng (TOC) làm mốc bắt đầu tính thời hạn bảo hành.' },
    @{ Field = 'Quy định bảo hành trong hợp đồng'; Detail = 'Thời hạn bảo hành (12 hay 24 tháng), mức tiền giữ lại (3%-5% giá trị quyết toán) và thời hạn phản hồi sự cố.' },
    @{ Field = 'Sổ theo dõi lỗi bảo hành (Defect Log)'; Detail = 'Danh sách các thông báo lỗi phát sinh trong kỳ DLP, thời gian phản hồi, biên bản khắc phục xong.' },
    @{ Field = 'Hồ sơ bảo lãnh bảo hành (nếu có)'; Detail = 'Thư bảo lãnh bảo hành ngân hàng thay thế tiền mặt giữ lại và ngày hết hạn bảo lãnh.' }
)
$Checklist = @(
    'Sổ theo dõi Thời hạn bảo hành và Danh mục lỗi bảo hành (DLP & Defect Register).',
    'Mẫu Phiếu yêu cầu bảo hành (Defect Notification) và Biên bản nghiệm thu khắc phục lỗi.',
    'Mẫu Biên bản xác nhận hoàn thành nghĩa vụ bảo hành công trình.',
    'Checklist hồ sơ đề nghị giải tỏa tiền giữ lại (Retention Release) hoặc hoàn trả Bảo lãnh bảo hành.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Theo dõi thời hạn bảo hành công trình và giải tỏa tiền giữ lại (Retention)'
            Category = 'Bất động sản, Xây dựng & Đấu thầu'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
