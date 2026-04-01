#!/usr/bin/env python3
"""
Goodness Definer - "什么是好"的定义器

功能：
1. 通过结构化访谈收集用户对"好"的定义
2. 从公开数据源验证用户的判断
3. 输出形式化的指标体系和权重建议

使用：
    python goodness_definer.py --interactive
    python goodness_definer.py --target "烟火气" --output result.json
"""

import json
import sys
from pathlib import Path

# ===== 配置 =====
CONFIG = {
    "version": "1.0.0",
    "description": "帮助用户明确'什么是好'的定义"
}


# ===== 核心方法 =====

def collect_preference(target: str) -> dict:
    """
    通过访谈收集用户的主观偏好
    
    Args:
        target: 评价对象（如"房子"、"小区"）
    
    Returns:
        用户的偏好定义
    """
    print(f"\n{'='*50}")
    print(f"正在定义: {target} 的'好'")
    print(f"{'='*50}")
    
    print("\n【第一步：关键词采集】")
    print(f"请列出你认为{target}什么是'好'？说出3-5个关键词")
    keywords = input("关键词（用逗号分隔）：").strip().split(",")
    keywords = [k.strip() for k in keywords if k.strip()]
    
    print("\n【第二步：优先级排序】")
    print("这些因素中，哪个最重要？其次呢？（按重要程度排序）")
    priority = input("优先级（用逗号分隔）：").strip().split(",")
    priority = [p.strip() for p in priority if p.strip()]
    
    print("\n【第三步：极端案例】")
    print(f"你觉得{target}的'差'是什么样子？举例说明")
    bad_example = input("差的例子：").strip()
    
    print("\n【第四步：原因追溯】")
    print("你为什么认为这些因素重要？背后的逻辑是什么？")
    reasoning = input("原因：").strip()
    
    return {
        "target": target,
        "keywords": keywords,
        "priority": priority,
        "bad_example": bad_example,
        "reasoning": reasoning
    }


def validate_with_data(preference: dict) -> dict:
    """
    用公开数据验证用户的偏好判断
    
    Args:
        preference: 用户偏好
    
    Returns:
        验证结果
    """
    print("\n【数据验证】")
    print("正在从公开数据源验证你的判断...")
    
    # 这里可以接入各种数据源
    # 1. 高德地图API - POI数据
    # 2. 大众点评 - 商家评分
    # 3. 百度热力图 - 人流数据
    # 4. 统计局数据
    
    print("[可选] 如果你有现成的数据文件，可以提供文件路径")
    data_path = input("数据文件路径（直接回车跳过）：").strip()
    
    if data_path and Path(data_path).exists():
        print(f"已加载数据：{data_path}")
        # 验证逻辑...
        validation_result = {
            "data_loaded": True,
            "path": data_path,
            "status": "待分析"
        }
    else:
        print("跳过数据验证，直接进入下一步")
        validation_result = {
            "data_loaded": False,
            "status": "未验证"
        }
    
    return validation_result


def formalize_definition(preference: dict, validation: dict) -> dict:
    """
    将主观偏好转化为形式化的指标定义
    
    Args:
        preference: 用户偏好
        validation: 验证结果
    
    Returns:
        形式化的定义
    """
    print("\n【形式化定义】")
    print("将你的描述转化为可计算的指标体系...")
    
    # 根据关键词自动归类
    categories = {
        "餐饮/美食": ["餐厅", "吃饭", "美食", "小吃", "餐饮", "烟火气"],
        "购物/便利": ["超市", "便利店", "购物", "买东西"],
        "交通/出行": ["地铁", "公交", "交通", "通勤", "方便"],
        "服务/配套": ["药店", "银行", "医院", "配套"],
        "环境/氛围": ["环境", "氛围", "人气", "安静"]
    }
    
    matched_categories = []
    for category, keywords in categories.items():
        for kw in preference.get("keywords", []):
            if any(k in kw.lower() for k in keywords):
                if category not in matched_categories:
                    matched_categories.append(category)
    
    # 生成默认权重（可根据用户优先级调整）
    n = len(matched_categories) if matched_categories else 3
    base_weight = 1.0 / max(n, 1)
    
    dimensions = []
    for i, cat in enumerate(matched_categories):
        dimensions.append({
            "name": cat,
            "weight": round(base_weight * (1 - i * 0.1), 2),
            "priority": i + 1,
            "from_keywords": preference.get("keywords", [])[i:i+3] if preference.get("keywords") else []
        })
    
    # 添加默认维度
    if not dimensions:
        dimensions = [
            {"name": "核心维度", "weight": 0.4, "priority": 1},
            {"name": "次要维度", "weight": 0.3, "priority": 2},
            {"name": "辅助维度", "weight": 0.3, "priority": 3}
        ]
    
    formal = {
        "target": preference.get("target", "未知"),
        "dimensions": dimensions,
        "confidence": "中等（待数据验证）",
        "preference_summary": {
            "keywords": preference.get("keywords", []),
            "priority": preference.get("priority", []),
            "bad_example": preference.get("bad_example", "")
        }
    }
    
    return formal


def generate_output(preference: dict, validation: dict, formal: dict) -> dict:
    """
    生成最终输出
    
    Args:
        preference: 用户偏好
        validation: 验证结果
        formal: 形式化定义
    
    Returns:
        完整的输出结果
    """
    output = {
        "version": "1.0",
        "target": formal.get("target"),
        "phase1_preference": preference,
        "phase2_validation": validation,
        "phase3_definition": formal,
        "recommendations": [
            "建议用实际数据验证权重是否合理",
            "可以迭代调整维度和权重",
            "验证定义能否有效区分好坏"
        ]
    }
    
    return output


def print_result(result: dict):
    """打印结果"""
    print("\n" + "="*60)
    print("【定义完成】")
    print("="*60)
    
    print(f"\n目标对象：{result.get('target')}")
    
    print("\n📋 维度定义：")
    for dim in result["phase3_definition"].get("dimensions", []):
        print(f"  {dim['priority']}. {dim['name']} (权重: {dim['weight']})")
    
    print("\n📊 指标来源：")
    pref = result["phase1_preference"]
    print(f"  关键词：{', '.join(pref.get('keywords', []))}")
    print(f"  优先级：{', '.join(pref.get('priority', []))}")
    print(f"  差的标准：{pref.get('bad_example', '未说明')}")
    
    print("\n💡 后续建议：")
    for rec in result.get("recommendations", []):
        print(f"  - {rec}")
    
    print("\n" + "="*60)


def interactive_mode():
    """交互模式"""
    print("=== Goodness Definer ===")
    print("帮助你定义'什么是好'")
    
    target = input("请输入要评价的对象（如：房子、小区、城市）：").strip()
    if not target:
        print("未输入目标，退出")
        return
    
    # 执行三阶段
    preference = collect_preference(target)
    validation = validate_with_data(preference)
    formal = formalize_definition(preference, validation)
    result = generate_output(preference, validation, formal)
    
    # 输出结果
    print_result(result)
    
    # 保存结果
    output_path = Path(f"goodness_definer_{target}.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print(f"\n结果已保存到：{output_path}")
    
    return result


def simple_mode(target: str, output_file: str = None):
    """简单模式 - 基于目标名称生成默认定义"""
    print(f"=== 快速定义：{target} ===")
    
    # 预定义模板
    templates = {
        "烟火气": {
            "keywords": ["餐饮丰富", "生活便利", "人气旺盛", "便捷性", "性价比"],
            "dimensions": [
                {"name": "餐饮丰富度", "weight": 0.35},
                {"name": "生活便利度", "weight": 0.25},
                {"name": "人气密度", "weight": 0.20},
                {"name": "交通便捷性", "weight": 0.10},
                {"name": "性价比", "weight": 0.10}
            ]
        },
        "房子": {
            "keywords": ["位置", "价格", "户型", "朝向", "装修"],
            "dimensions": [
                {"name": "位置便利", "weight": 0.30},
                {"name": "价格合理", "weight": 0.25},
                {"name": "户型合理", "weight": 0.20},
                {"name": "朝向采光", "weight": 0.15},
                {"name": "装修状况", "weight": 0.10}
            ]
        },
        "小区": {
            "keywords": ["环境", "物业", "交通", "配套", "邻里"],
            "dimensions": [
                {"name": "居住环境", "weight": 0.25},
                {"name": "物业管理", "weight": 0.20},
                {"name": "交通便利", "weight": 0.20},
                {"name": "周边配套", "weight": 0.20},
                {"name": "邻里素质", "weight": 0.15}
            ]
        }
    }
    
    # 匹配模板或用默认
    template = templates.get(target, templates.get("小区"))
    
    result = {
        "version": "1.0",
        "target": target,
        "phase1_preference": {
            "keywords": template["keywords"],
            "note": "基于通用模板，具体权重需你确认"
        },
        "phase3_definition": {
            "dimensions": template["dimensions"],
            "confidence": "中等（待你验证）"
        }
    }
    
    print_result(result)
    
    if output_file:
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        print(f"\n结果已保存到：{output_file}")
    
    return result


# ===== 主入口 =====

if __name__ == "__main__":
    args = sys.argv[1:]
    
    if "--help" in args or "-h" in args:
        print(__doc__)
        sys.exit(0)
    
    if "--interactive" in args:
        interactive_mode()
    elif "--target" in args:
        idx = args.index("--target")
        target = args[idx + 1] if idx + 1 < len(args) else "默认"
        output = args[idx + 2] if idx + 2 < len(args) and not args[idx + 2].startswith("--") else None
        simple_mode(target, output)
    else:
        # 默认交互模式
        interactive_mode()