import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
