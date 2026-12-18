#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="348"
SKILL_SLUG="reb-defect-liability-warranty-track"
REPO_URL="https://github.com/vbc-official/reb-defect-liability-warranty-track.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Biên bản nghiệm thu bàn giao công trình" "Ngày nghiệm thu đưa công trình vào sử dụng (TOC) làm mốc bắt đầu tính thời hạn bảo hành."
  printf '  - %s: %s\n' "Quy định bảo hành trong hợp đồng" "Thời hạn bảo hành (12 hay 24 tháng), mức tiền giữ lại (3%-5% giá trị quyết toán) và thời hạn phản hồi sự cố."
  printf '  - %s: %s\n' "Sổ theo dõi lỗi bảo hành (Defect Log)" "Danh sách các thông báo lỗi phát sinh trong kỳ DLP, thời gian phản hồi, biên bản khắc phục xong."
  printf '  - %s: %s\n' "Hồ sơ bảo lãnh bảo hành (nếu có)" "Thư bảo lãnh bảo hành ngân hàng thay thế tiền mặt giữ lại và ngày hết hạn bảo lãnh."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Sổ theo dõi Thời hạn bảo hành và Danh mục lỗi bảo hành (DLP & Defect Register)."
  printf '%s\n' "2. [ ] Mẫu Phiếu yêu cầu bảo hành (Defect Notification) và Biên bản nghiệm thu khắc phục lỗi."
  printf '%s\n' "3. [ ] Mẫu Biên bản xác nhận hoàn thành nghĩa vụ bảo hành công trình."
  printf '%s\n' "4. [ ] Checklist hồ sơ đề nghị giải tỏa tiền giữ lại (Retention Release) hoặc hoàn trả Bảo lãnh bảo hành."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
