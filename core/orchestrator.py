#!/usr/bin/env python3
"""
Autonomous Penetration Testing System - Core Orchestrator
Coordinates AI agents for comprehensive security assessment
"""

import asyncio
import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any, Optional

from ai_agents import (
    StrategicCommander, ReconSpecialist, VulnResearcher,
    ExploitDeveloper, ToolMaster, ReportGenerator
)
from vulnerability_engine import VulnerabilityEngine
from exploit_engine import ExploitEngine
from report_engine import ReportEngine

class AutonomousPentestOrchestrator:
    """Main orchestrator for the autonomous penetration testing system"""
    
    def __init__(self, targets: str, mode: str, phase: str):
        self.targets = [t.strip() for t in targets.split(',')]
        self.mode = mode  # pentest, hunt, hack
        self.phase = phase  # reconnaissance, vulnerability-assessment, exploitation, reporting
        self.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Initialize AI Agents
        self.strategic_commander = StrategicCommander()
        self.recon_specialist = ReconSpecialist()
        self.vuln_researcher = VulnResearcher()
        self.exploit_developer = ExploitDeveloper()
        self.tool_master = ToolMaster()
        self.report_generator = ReportGenerator()
        
        # Initialize Engines
        self.vuln_engine = VulnerabilityEngine()
        self.exploit_engine = ExploitEngine()
        self.report_engine = ReportEngine()
        
        # Results storage
        self.results = {
            'targets': self.targets,
            'mode': self.mode,
            'phase': self.phase,
            'session_id': self.session_id,
            'findings': [],
            'exploits': [],
            'evidence': [],
            'recommendations': []
        }
        
        # Create results directory
        self.results_dir = Path(f"results/{self.phase}")
        self.results_dir.mkdir(parents=True, exist_ok=True)

    async def execute_phase(self):
        """Execute the specified phase of penetration testing"""
        print(f"🚀 Starting {self.phase} phase for {self.mode} on targets: {', '.join(self.targets)}")
        
        if self.phase == "reconnaissance":
            await self.execute_reconnaissance()
        elif self.phase == "vulnerability-assessment":
            await self.execute_vulnerability_assessment()
        elif self.phase == "exploitation":
            await self.execute_exploitation()
        elif self.phase == "reporting":
            await self.execute_reporting()
        
        # Save phase results
        await self.save_phase_results()

    async def execute_reconnaissance(self):
        """Execute comprehensive reconnaissance phase"""
        print("🔍 Executing Reconnaissance Phase")
        
        # Strategic Commander creates reconnaissance strategy
        strategy = await self.strategic_commander.create_recon_strategy(self.targets, self.mode)
        
        # Parallel reconnaissance tasks
        recon_tasks = []
        for target in self.targets:
            recon_tasks.extend([
                self.recon_specialist.subdomain_enumeration(target),
                self.recon_specialist.port_scanning(target),
                self.recon_specialist.service_enumeration(target),
                self.recon_specialist.web_technology_detection(target),
                self.recon_specialist.osint_gathering(target),
                self.recon_specialist.certificate_transparency(target),
                self.recon_specialist.github_reconnaissance(target),
                self.recon_specialist.social_media_intelligence(target)
            ])
        
        # Execute all reconnaissance tasks in parallel
        recon_results = await asyncio.gather(*recon_tasks, return_exceptions=True)
        
        # Process and store results
        for result in recon_results:
            if not isinstance(result, Exception):
                self.results['findings'].extend(result.get('findings', []))
                self.results['evidence'].extend(result.get('evidence', []))

    async def execute_vulnerability_assessment(self):
        """Execute comprehensive vulnerability assessment"""
        print("🔬 Executing Vulnerability Assessment Phase")
        
        # Load reconnaissance results
        recon_data = await self.load_phase_results('reconnaissance')
        
        # Strategic Commander analyzes recon data and creates vuln assessment strategy
        strategy = await self.strategic_commander.create_vuln_strategy(recon_data, self.mode)
        
        # Parallel vulnerability assessment tasks
        vuln_tasks = []
        for target in self.targets:
            vuln_tasks.extend([
                self.vuln_researcher.web_vulnerability_scan(target),
                self.vuln_researcher.network_vulnerability_scan(target),
                self.vuln_researcher.ssl_tls_assessment(target),
                self.vuln_researcher.cms_vulnerability_scan(target),
                self.vuln_researcher.api_security_assessment(target),
                self.vuln_researcher.mobile_app_analysis(target),
                self.vuln_researcher.smart_contract_analysis(target),
                self.vuln_researcher.zero_day_research(target, recon_data)
            ])
        
        # Tool Master creates custom scanners based on findings
        custom_scanners = await self.tool_master.create_custom_scanners(recon_data)
        for scanner in custom_scanners:
            vuln_tasks.append(self.tool_master.execute_custom_scanner(scanner))
        
        # Execute all vulnerability assessment tasks in parallel
        vuln_results = await asyncio.gather(*vuln_tasks, return_exceptions=True)
        
        # Process and categorize vulnerabilities
        for result in vuln_results:
            if not isinstance(result, Exception):
                vulnerabilities = result.get('vulnerabilities', [])
                for vuln in vulnerabilities:
                    # Enhance vulnerability with AI analysis
                    enhanced_vuln = await self.vuln_researcher.enhance_vulnerability(vuln)
                    self.results['findings'].append(enhanced_vuln)

    async def execute_exploitation(self):
        """Execute exploitation phase with PoC generation"""
        print("💥 Executing Exploitation Phase")
        
        # Load vulnerability assessment results
        vuln_data = await self.load_phase_results('vulnerability-assessment')
        
        # Strategic Commander prioritizes vulnerabilities for exploitation
        exploitation_plan = await self.strategic_commander.create_exploitation_plan(vuln_data, self.mode)
        
        # Parallel exploitation tasks
        exploit_tasks = []
        for vulnerability in vuln_data.get('findings', []):
            if vulnerability.get('severity') in ['Critical', 'High', 'Medium']:
                exploit_tasks.extend([
                    self.exploit_developer.generate_exploit(vulnerability),
                    self.exploit_developer.create_poc(vulnerability),
                    self.exploit_developer.verify_exploit(vulnerability),
                    self.tool_master.create_custom_payload(vulnerability)
                ])
        
        # Execute exploitation tasks
        exploit_results = await asyncio.gather(*exploit_tasks, return_exceptions=True)
        
        # Process exploitation results
        for result in exploit_results:
            if not isinstance(result, Exception):
                if result.get('exploit_code'):
                    self.results['exploits'].append(result)
                if result.get('poc_evidence'):
                    self.results['evidence'].append(result.get('poc_evidence'))

    async def execute_reporting(self):
        """Execute comprehensive reporting phase"""
        print("📊 Executing Reporting Phase")
        
        # Load all previous phase results
        all_results = {}
        for phase in ['reconnaissance', 'vulnerability-assessment', 'exploitation']:
            phase_data = await self.load_phase_results(phase)
            all_results[phase] = phase_data
        
        # Strategic Commander creates reporting strategy
        report_strategy = await self.strategic_commander.create_report_strategy(all_results, self.mode)
        
        # Report Generator creates comprehensive reports
        if self.mode == 'pentest':
            report = await self.report_generator.generate_pentest_report(all_results)
        elif self.mode == 'hunt':
            report = await self.report_generator.generate_bug_bounty_report(all_results)
        elif self.mode == 'hack':
            report = await self.report_generator.generate_ethical_hacking_report(all_results)
        
        self.results['final_report'] = report

    async def load_phase_results(self, phase: str) -> Dict[str, Any]:
        """Load results from a previous phase"""
        phase_file = Path(f"results/{phase}/results.json")
        if phase_file.exists():
            with open(phase_file, 'r') as f:
                return json.load(f)
        return {}

    async def save_phase_results(self):
        """Save current phase results"""
        results_file = self.results_dir / "results.json"
        with open(results_file, 'w') as f:
            json.dump(self.results, f, indent=2, default=str)
        
        print(f"✅ Phase {self.phase} completed. Results saved to {results_file}")

async def main():
    parser = argparse.ArgumentParser(description='Autonomous Penetration Testing System')
    parser.add_argument('--targets', required=True, help='Comma-separated list of targets')
    parser.add_argument('--mode', required=True, choices=['pentest', 'hunt', 'hack'], 
                       help='Testing mode')
    parser.add_argument('--phase', required=True, 
                       choices=['reconnaissance', 'vulnerability-assessment', 'exploitation', 'reporting'],
                       help='Phase to execute')
    
    args = parser.parse_args()
    
    orchestrator = AutonomousPentestOrchestrator(args.targets, args.mode, args.phase)
    await orchestrator.execute_phase()

if __name__ == "__main__":
    asyncio.run(main())