#!/usr/bin/env python3
"""Python runner and input validator for reb-defect-liability-warranty-track."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "348",
  "slug": "reb-defect-liability-warranty-track",
  "title": "Theo dõi thời hạn bảo hành công trình và giải tỏa tiền giữ lại (Retention)",
  "description": "Quản lý giai đoạn bảo hành công trình (Defect Liability Period - DLP), quy trình tiếp nhận và xử lý sự cố bảo hành, nghiệm thu hết hạn bảo hành và thủ tục giải tỏa tiền giữ lại (Retention Money) hoặc Bảo lãnh bảo hành.",
  "category": "Bất động sản, Xây dựng & Đấu thầu",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Biên bản nghiệm thu bàn giao công trình",
      "detail": "Ngày nghiệm thu đưa công trình vào sử dụng (TOC) làm mốc bắt đầu tính thời hạn bảo hành."
    },
    {
      "field": "Quy định bảo hành trong hợp đồng",
      "detail": "Thời hạn bảo hành (12 hay 24 tháng), mức tiền giữ lại (3%-5% giá trị quyết toán) và thời hạn phản hồi sự cố."
    },
    {
      "field": "Sổ theo dõi lỗi bảo hành (Defect Log)",
      "detail": "Danh sách các thông báo lỗi phát sinh trong kỳ DLP, thời gian phản hồi, biên bản khắc phục xong."
    },
    {
      "field": "Hồ sơ bảo lãnh bảo hành (nếu có)",
      "detail": "Thư bảo lãnh bảo hành ngân hàng thay thế tiền mặt giữ lại và ngày hết hạn bảo lãnh."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác lập mốc bắt đầu và kết thúc thời hạn bảo hành (DLP)",
      "actions": [
        "Ghi nhận ngày ký Biên bản nghiệm thu bàn giao hoàn thành công trình (TOC) làm ngày bắt đầu DLP.",
        "Thiết lập lịch nhắc kiểm tra tổng thể định kỳ (thường 6 tháng/lần và 30 ngày trước khi kết thúc DLP)."
      ]
    },
    {
      "stepTitle": "Thiết lập quy trình thông báo và xử lý lỗi bảo hành (Defect Notification)",
      "actions": [
        "Khi phát sinh lỗi (thấm dột, nứt, hỏng thiết bị MEP), Chủ đầu tư gửi Phiếu yêu cầu bảo hành kèm ảnh chụp và ấn định thời hạn khắc phục (ví dụ: 24h với sự cố khẩn, 7 ngày với lỗi thông thường).",
        "Nếu nhà thầu không khắc phục đúng hạn sau khi đã nhắc nhở bằng văn bản, Chủ đầu tư có quyền thuê bên thứ ba sửa chữa và khấu trừ chi phí trực tiếp vào tiền giữ lại (Retention)."
      ]
    },
    {
      "stepTitle": "Theo dõi cơ chế thay thế tiền giữ lại bằng Bảo lãnh bảo hành",
      "actions": [
        "Trường hợp nhà thầu muốn rút 5% tiền mặt giữ lại ngay sau khi bàn giao: kiểm tra hợp đồng có cho phép nộp Thư bảo lãnh bảo hành ngân hàng vô điều kiện tương đương 5% để đổi lấy tiền mặt hay không.",
        "Kiểm tra hiệu lực Bảo lãnh bảo hành phải vượt quá ngày hết hạn DLP ít nhất 30 ngày."
      ]
    },
    {
      "stepTitle": "Kiểm tra nghiệm thu kết thúc thời hạn bảo hành (Final Inspection)",
      "actions": [
        "Trước ngày hết hạn DLP 15-30 ngày, tổ chức kiểm tra lại toàn bộ công trình và rà soát toàn bộ các lỗi đã thông báo trong kỳ DLP.",
        "Đảm bảo 100% các lỗi bảo hành đã được khắc phục triệt để và ký Biên bản xác nhận hoàn thành nghĩa vụ bảo hành công trình."
      ]
    },
    {
      "stepTitle": "Thực hiện thủ tục giải tỏa tiền giữ lại / hoàn trả Bảo lãnh bảo hành",
      "actions": [
        "Nhà thầu nộp Hồ sơ đề nghị giải tỏa Retention gồm: Đề nghị thanh toán, Biên bản xác nhận hoàn thành bảo hành, Biên bản đối chiếu công nợ.",
        "Chủ đầu tư giải ngân phần tiền giữ lại (hoặc gửi văn bản xác nhận giải tỏa Bảo lãnh bảo hành cho ngân hàng)."
      ]
    }
  ],
  "rules": [
    "Thời hạn bảo hành tối thiểu theo Nghị định 06/2021/NĐ-CP: Không ít hơn 24 tháng đối với công trình cấp đặc biệt và cấp I; không ít hơn 12 tháng đối với các công trình cấp còn lại (kể từ ngày nghiệm thu đưa vào sử dụng).",
    "Mức tiền bảo hành công trình sử dụng vốn nhà nước (Nghị định 06/2021): 3% giá trị hợp đồng đối với công trình có thời hạn bảo hành >= 24 tháng; 5% đối với công trình có thời hạn bảo hành 12 tháng.",
    "Chi phí sửa chữa bên thứ ba = Chi phí thực tế thuê đơn vị khắc phục + Chi phí quản lý (nếu hợp đồng quy định), được trừ thẳng vào Retention Money."
  ],
  "pitfalls": [
    "Không lập Biên bản xác nhận bàn giao (TOC) rõ ràng khiến các bên tranh cãi về mốc bắt đầu tính 12-24 tháng bảo hành.",
    "Chủ đầu tư tự ý thuê bên thứ ba sửa lỗi mà không gửi thông báo yêu cầu bảo hành và ấn định thời hạn hợp lý cho nhà thầu trước, dẫn đến không thể khấu trừ tiền giữ lại.",
    "Nhà thầu quên theo dõi ngày hết hạn DLP nên không làm thủ tục nghiệm thu kết thúc bảo hành, để tiền giữ lại bị treo nhiều năm."
  ],
  "checklist": [
    "Sổ theo dõi Thời hạn bảo hành và Danh mục lỗi bảo hành (DLP & Defect Register).",
    "Mẫu Phiếu yêu cầu bảo hành (Defect Notification) và Biên bản nghiệm thu khắc phục lỗi.",
    "Mẫu Biên bản xác nhận hoàn thành nghĩa vụ bảo hành công trình.",
    "Checklist hồ sơ đề nghị giải tỏa tiền giữ lại (Retention Release) hoặc hoàn trả Bảo lãnh bảo hành."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
