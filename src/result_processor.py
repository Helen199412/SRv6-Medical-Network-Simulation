#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数值仿真结果后处理脚本
解析 flowmonitor.xml 和 pcap 文件，生成图表和统计分析
作者：昆明医科大学 现代教育技术中心
日期：2026-06-25
"""

import os
import sys
import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt
import numpy as np
from collections import defaultdict

def parse_flowmonitor(xml_file):
    """解析FlowMonitor XML文件"""
    if not os.path.exists(xml_file):
        print(f"错误：文件不存在 - {xml_file}")
        return None
    
    try:
        tree = ET.parse(xml_file)
        root = tree.getroot()
    except Exception as e:
        print(f"错误：解析XML失败 - {e}")
        return None
    
    results = []
    for flow in root.findall('.//Flow'):
        try:
            flow_id = flow.get('flowId')
            delay_mean = float(flow.find('DelayMean').text) * 1000  # 转换为ms
            throughput = float(flow.find('Throughput').text) / 1e6  # Mbps
            packet_loss_ratio = float(flow.find('PacketLossRatio').text)
            rx_packets = int(flow.find('RxPackets').text)
            tx_packets = int(flow.find('TxPackets').text)
            
            results.append({
                'flow_id': flow_id,
                'delay': delay_mean,
                'throughput': throughput,
                'packet_loss': packet_loss_ratio,
                'rx_packets': rx_packets,
                'tx_packets': tx_packets,
            })
        except Exception as e:
            print(f"警告：解析Flow {flow.get('flowId')} 失败 - {e}")
            continue
    
    return results

def plot_delay_comparison(srv6_results, mpls_results):
    """绘制SRv6 vs MPLS时延对比图"""
    if not srv6_results or not mpls_results:
        print("错误：数据不足，无法绘图")
        return
    
    # 准备数据
    labels = [f"Flow {r['flow_id']}" for r in srv6_results]
    srv6_delays = [r['delay'] for r in srv6_results]
    mpls_delays = [r['delay'] for r in mpls_results]
    
    # 创建图表
    x = np.arange(len(labels))
    width = 0.35
    
    fig, ax = plt.subplots(figsize=(12, 6))
    bars1 = ax.bar(x - width/2, srv6_delays, width, 
                    label='SRv6', color='#1E86A0', alpha=0.8)
    bars2 = ax.bar(x + width/2, mpls_delays, width, 
                    label='MPLS', color='#A23B72', alpha=0.8)
    
    # 设置标签
    ax.set_ylabel('平均时延 (ms)', fontsize=12)
    ax.set_xlabel('数据流', fontsize=12)
    ax.set_title('SRv6 vs MPLS 时延对比', fontsize=14, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=45, ha='right')
    ax.legend(fontsize=11)
    ax.grid(axis='y', alpha=0.3)
    
    # 添加数值标签
    for bars in [bars1, bars2]:
        for bar in bars:
            height = bar.get_height()
            ax.annotate(f'{height:.2f}',
                        xy=(bar.get_x() + bar.get_width() / 2, height),
                        xytext=(0, 3),
                        textcoords="offset points",
                        ha='center', va='bottom', fontsize=9)
    
    # 计算改进比例
    improvements = []
    for i in range(len(srv6_delays)):
        if mpls_delays[i] > 0:
            imp = (mpls_delays[i] - srv6_delays[i]) / mpls_delays[i] * 100
            improvements.append(imp)
    
    if improvements:
        avg_imp = np.mean(improvements)
        ax.text(0.02, 0.98, f'平均降低：{avg_imp:.1f}%', 
                transform=ax.transAxes, fontsize=11, 
                verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    fig.tight_layout()
    plt.savefig('delay_comparison.png', dpi=300, bbox_inches='tight')
    print("✅ 已保存图表：delay_comparison.png")
    
    # 关闭图表，避免内存泄漏
    plt.close(fig)

def plot_throughput_comparison(srv6_results, mpls_results):
    """绘制SRv6 vs MPLS吞吐量对比图"""
    if not srv6_results or not mpls_results:
        print("错误：数据不足，无法绘图")
        return
    
    labels = [f"Flow {r['flow_id']}" for r in srv6_results]
    srv6_throughput = [r['throughput'] for r in srv6_results]
    mpls_throughput = [r['throughput'] for r in mpls_results]
    
    x = np.arange(len(labels))
    width = 0.35
    
    fig, ax = plt.subplots(figsize=(12, 6))
    bars1 = ax.bar(x - width/2, srv6_throughput, width, 
                    label='SRv6', color='#2E8B57', alpha=0.8)
    bars2 = ax.bar(x + width/2, mpls_throughput, width, 
                    label='MPLS', color='#DC143C', alpha=0.8)
    
    ax.set_ylabel('吞吐量 (Mbps)', fontsize=12)
    ax.set_xlabel('数据流', fontsize=12)
    ax.set_title('SRv6 vs MPLS 吞吐量对比', fontsize=14, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=45, ha='right')
    ax.legend(fontsize=11)
    ax.grid(axis='y', alpha=0.3)
    
    for bars in [bars1, bars2]:
        for bar in bars:
            height = bar.get_height()
            ax.annotate(f'{height:.2f}',
                        xy=(bar.get_x() + bar.get_width() / 2, height),
                        xytext=(0, 3),
                        textcoords="offset points",
                        ha='center', va='bottom', fontsize=9)
    
    fig.tight_layout()
    plt.savefig('throughput_comparison.png', dpi=300, bbox_inches='tight')
    print("✅ 已保存图表：throughput_comparison.png")
    plt.close(fig)

def generate_statistics_report(srv6_results, mpls_results):
    """生成统计报告"""
    if not srv6_results or not mpls_results:
        print("错误：数据不足，无法生成报告")
        return
    
    report = []
    report.append("=" * 80)
    report.append("数值仿真结果统计分析报告")
    report.append("=" * 80)
    report.append("")
    
    # 基本统计
    srv6_avg_delay = np.mean([r['delay'] for r in srv6_results])
    mpls_avg_delay = np.mean([r['delay'] for r in mpls_results])
    srv6_avg_throughput = np.mean([r['throughput'] for r in srv6_results])
    mpls_avg_throughput = np.mean([r['throughput'] for r in mpls_results])
    
    report.append("【基本统计】")
    report.append(f"  SRv6 平均时延：{srv6_avg_delay:.2f} ms")
    report.append(f"  MPLS 平均时延：{mpls_avg_delay:.2f} ms")
    report.append(f"  时延降低比例：{(mpls_avg_delay - srv6_avg_delay) / mpls_avg_delay * 100:.1f}%")
    report.append(f"  SRv6 平均吞吐量：{srv6_avg_throughput:.2f} Mbps")
    report.append(f"  MPLS 平均吞吐量：{mpls_avg_throughput:.2f} Mbps")
    report.append("")
    
    # 逐流统计
    report.append("【逐流统计】")
    report.append(f"{'Flow ID':<10} {'SRv6时延(ms)':<18} {'MPLS时延(ms)':<18} {'降低比例(%)':<15} {'SRv6吞吐量(Mbps)':<20} {'MPLS吞吐量(Mbps)':<20}")
    report.append("-" * 100)
    
    for i in range(len(srv6_results)):
        srv6 = srv6_results[i]
        mpls = mpls_results[i]
        if mpls['delay'] > 0:
            imp = (mpls['delay'] - srv6['delay']) / mpls['delay'] * 100
        else:
            imp = 0.0
        
        report.append(f"{srv6['flow_id']:<10} {srv6['delay']:<18.2f} {mpls['delay']:<18.2f} {imp:<15.1f} {srv6['throughput']:<20.2f} {mpls['throughput']:<20.2f}")
    
    report.append("")
    report.append("=" * 80)
    
    # 保存报告
    report_text = "\n".join(report)
    with open('statistics_report.txt', 'w', encoding='utf-8') as f:
        f.write(report_text)
    
    print("✅ 已保存统计报告：statistics_report.txt")
    print("\n" + report_text)

def main():
    print("=" * 80)
    print("数值仿真结果后处理")
    print("=" * 80)
    print("")
    
    # 检查文件
    srv6_xml = 'flowmonitor-srv6.xml'
    mpls_xml = 'flowmonitor-mpls.xml'
    
    # 如果指定了文件路径，使用指定的
    if len(sys.argv) > 1:
        srv6_xml = sys.argv[1]
    if len(sys.argv) > 2:
        mpls_xml = sys.argv[2]
    
    print(f"SRv6 FlowMonitor：{srv6_xml}")
    print(f"MPLS FlowMonitor：{mpls_xml}")
    print("")
    
    # 解析结果
    print("正在解析 SRv6 结果...")
    srv6_results = parse_flowmonitor(srv6_xml)
    
    print("正在解析 MPLS 结果...")
    mpls_results = parse_flowmonitor(mpls_xml)
    
    if not srv6_results or not mpls_results:
        print("错误：无法解析结果文件")
        print("提示：请先运行数值仿真，生成结果文件")
        return 1
    
    print(f"✅ 解析完成：SRv6 ({len(srv6_results)} flows), MPLS ({len(mpls_results)} flows)")
    print("")
    
    # 生成图表
    print("正在生成时延对比图...")
    plot_delay_comparison(srv6_results, mpls_results)
    
    print("正在生成吞吐量对比图...")
    plot_throughput_comparison(srv6_results, mpls_results)
    
    # 生成统计报告
    print("正在生成统计报告...")
    generate_statistics_report(srv6_results, mpls_results)
    
    print("")
    print("=" * 80)
    print("后处理完成！")
    print("生成文件：")
    print("  1. delay_comparison.png - 时延对比图")
    print("  2. throughput_comparison.png - 吞吐量对比图")
    print("  3. statistics_report.txt - 统计报告")
    print("=" * 80)
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
