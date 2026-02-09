"""
Comparison Runner - Automated Testing and Benchmarking

This script runs both the pipeline and baseline approaches on all test inputs,
then generates a comparison report to evaluate which approach produces better content.
"""

import json
import os
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any
import time

from narrative_engine import NarrativeEngine
from single_prompt_baseline import SinglePromptBaseline


class ComparisonRunner:
    """
    Automated testing suite that compares pipeline vs baseline approaches.
    """
    
    def __init__(
        self,
        test_inputs_dir: str = "data/test_inputs",
        results_dir: str = "results",
        character_config_path: str = "config/character_config.json"
    ):
        """
        Initialize the comparison runner.
        
        Args:
            test_inputs_dir: Directory containing test input files
            results_dir: Directory to save results
            character_config_path: Path to character configuration
        """
        self.test_inputs_dir = Path(test_inputs_dir)
        self.results_dir = Path(results_dir)
        self.character_config_path = character_config_path
        
        # Initialize both approaches
        print("🔧 Initializing engines...")
        self.pipeline_engine = NarrativeEngine(
            character_config_path=character_config_path
        )
        self.baseline = SinglePromptBaseline(
            character_config_path=character_config_path
        )
        
        print("✅ Engines initialized\n")
    
    def load_test_inputs(self) -> List[Dict[str, str]]:
        """
        Load all test input files.
        
        Returns:
            List of dictionaries with 'filename', 'content', and 'topic'
        """
        test_files = sorted(self.test_inputs_dir.glob("*.txt"))
        
        if not test_files:
            raise ValueError(f"No test input files found in {self.test_inputs_dir}")
        
        inputs = []
        for filepath in test_files:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read().strip()
            
            # Determine topic based on filename
            filename = filepath.name
            if "tech_news" in filename:
                topic = "regulasi teknologi AI"
            elif "social_trend" in filename:
                topic = "fenomena sosial dan teknologi"
            elif "industry_report" in filename:
                topic = "masa depan pekerjaan dan AI"
            elif "controversy" in filename:
                topic = "etika dan privasi dalam AI"
            elif "educational" in filename:
                topic = "teknologi AI dan edukasi"
            else:
                topic = "teknologi dan AI"
            
            inputs.append({
                "filename": filename,
                "content": content,
                "topic": topic
            })
        
        return inputs
    
    def run_comparison(
        self,
        test_inputs: List[Dict[str, str]] = None,
        save_individual: bool = True
    ) -> Dict[str, Any]:
        """
        Run both approaches on all test inputs and collect results.
        
        Args:
            test_inputs: List of test inputs, or None to load from directory
            save_individual: Whether to save individual results to separate files
            
        Returns:
            Dictionary containing all results and comparison metrics
        """
        if test_inputs is None:
            test_inputs = self.load_test_inputs()
        
        print("=" * 80)
        print(f"🚀 STARTING COMPARISON RUN")
        print(f"📊 Testing with {len(test_inputs)} inputs")
        print("=" * 80 + "\n")
        
        comparison_results = {
            "timestamp": datetime.now().isoformat(),
            "test_inputs": [],
            "summary": {}
        }
        
        for i, test_input in enumerate(test_inputs, 1):
            print(f"\n{'='*80}")
            print(f"📝 TEST CASE {i}/{len(test_inputs)}: {test_input['filename']}")
            print(f"{'='*80}\n")
            
            result = {
                "test_number": i,
                "filename": test_input['filename'],
                "topic": test_input['topic'],
                "input_preview": test_input['content'][:200] + "...",
                "pipeline_result": None,
                "baseline_result": None
            }
            
            # Run Pipeline Approach
            try:
                print(f"\n🔵 Running PIPELINE approach...")
                pipeline_result = self.pipeline_engine.process_pipeline(
                    raw_input=test_input['content'],
                    topic=test_input['topic'],
                    max_retries=2,
                    min_score=6
                )
                result["pipeline_result"] = pipeline_result
                
                if save_individual:
                    self.pipeline_engine.save_result(
                        pipeline_result,
                        output_dir=str(self.results_dir / "pipeline")
                    )
                
                print(f"✅ Pipeline completed: Score {pipeline_result['score']}/10")
                
            except Exception as e:
                print(f"❌ Pipeline failed: {str(e)}")
                result["pipeline_result"] = {"error": str(e)}
            
            # Wait a bit between runs to avoid rate limits
            time.sleep(2)
            
            # Run Baseline Approach
            try:
                print(f"\n🟡 Running BASELINE approach...")
                baseline_result = self.baseline.generate(
                    raw_input=test_input['content'],
                    topic=test_input['topic']
                )
                result["baseline_result"] = baseline_result
                
                if save_individual:
                    self.baseline.save_result(
                        baseline_result,
                        output_dir=str(self.results_dir / "baseline")
                    )
                
                print(f"✅ Baseline completed in {baseline_result['duration_seconds']:.2f}s")
                
            except Exception as e:
                print(f"❌ Baseline failed: {str(e)}")
                result["baseline_result"] = {"error": str(e)}
            
            comparison_results["test_inputs"].append(result)
            
            print(f"\n{'='*80}")
            print(f"✅ TEST CASE {i} COMPLETED")
            print(f"{'='*80}\n")
            
            # Wait between test cases
            if i < len(test_inputs):
                time.sleep(3)
        
        # Generate summary statistics
        comparison_results["summary"] = self._generate_summary(comparison_results)
        
        return comparison_results
    
    def _generate_summary(self, results: Dict[str, Any]) -> Dict[str, Any]:
        """Generate summary statistics from comparison results."""
        summary = {
            "total_tests": len(results["test_inputs"]),
            "pipeline_stats": {
                "successful": 0,
                "failed": 0,
                "avg_duration": 0,
                "avg_score": 0,
                "total_retries": 0,
                "scores_distribution": []
            },
            "baseline_stats": {
                "successful": 0,
                "failed": 0,
                "avg_duration": 0
            }
        }
        
        pipeline_durations = []
        pipeline_scores = []
        baseline_durations = []
        
        for test in results["test_inputs"]:
            # Pipeline stats
            if test["pipeline_result"] and "error" not in test["pipeline_result"]:
                summary["pipeline_stats"]["successful"] += 1
                pipeline_durations.append(test["pipeline_result"]["duration_seconds"])
                pipeline_scores.append(test["pipeline_result"]["score"])
                summary["pipeline_stats"]["total_retries"] += test["pipeline_result"]["retries"]
                summary["pipeline_stats"]["scores_distribution"].append({
                    "test": test["filename"],
                    "score": test["pipeline_result"]["score"]
                })
            else:
                summary["pipeline_stats"]["failed"] += 1
            
            # Baseline stats
            if test["baseline_result"] and "error" not in test["baseline_result"]:
                summary["baseline_stats"]["successful"] += 1
                baseline_durations.append(test["baseline_result"]["duration_seconds"])
            else:
                summary["baseline_stats"]["failed"] += 1
        
        # Calculate averages
        if pipeline_durations:
            summary["pipeline_stats"]["avg_duration"] = sum(pipeline_durations) / len(pipeline_durations)
            summary["pipeline_stats"]["avg_score"] = sum(pipeline_scores) / len(pipeline_scores)
        
        if baseline_durations:
            summary["baseline_stats"]["avg_duration"] = sum(baseline_durations) / len(baseline_durations)
        
        return summary
    
    def save_comparison_report(
        self,
        results: Dict[str, Any],
        output_filename: str = None
    ) -> str:
        """
        Save comparison results to JSON file.
        
        Args:
            results: Comparison results dictionary
            output_filename: Custom filename, or None to auto-generate
            
        Returns:
            Path to saved file
        """
        os.makedirs(self.results_dir, exist_ok=True)
        
        if output_filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_filename = f"comparison_report_{timestamp}.json"
        
        filepath = self.results_dir / output_filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"\n💾 Comparison report saved to: {filepath}")
        return str(filepath)
    
    def print_summary(self, results: Dict[str, Any]):
        """Print a human-readable summary of comparison results."""
        summary = results["summary"]
        
        print("\n" + "=" * 80)
        print("📊 COMPARISON SUMMARY")
        print("=" * 80)
        
        print(f"\n📝 Total Tests: {summary['total_tests']}")
        
        print(f"\n🔵 PIPELINE APPROACH:")
        print(f"   ✅ Successful: {summary['pipeline_stats']['successful']}")
        print(f"   ❌ Failed: {summary['pipeline_stats']['failed']}")
        print(f"   ⏱️  Avg Duration: {summary['pipeline_stats']['avg_duration']:.2f}s")
        print(f"   📊 Avg Score: {summary['pipeline_stats']['avg_score']:.1f}/10")
        print(f"   🔄 Total Retries: {summary['pipeline_stats']['total_retries']}")
        
        print(f"\n🟡 BASELINE APPROACH:")
        print(f"   ✅ Successful: {summary['baseline_stats']['successful']}")
        print(f"   ❌ Failed: {summary['baseline_stats']['failed']}")
        print(f"   ⏱️  Avg Duration: {summary['baseline_stats']['avg_duration']:.2f}s")
        
        print(f"\n📈 SCORE DISTRIBUTION (Pipeline):")
        for item in summary['pipeline_stats']['scores_distribution']:
            print(f"   {item['test']}: {item['score']}/10")
        
        print("\n" + "=" * 80)
        print("💡 ANALYSIS")
        print("=" * 80)
        
        # Simple analysis
        if summary['pipeline_stats']['avg_duration'] > summary['baseline_stats']['avg_duration']:
            diff = summary['pipeline_stats']['avg_duration'] - summary['baseline_stats']['avg_duration']
            print(f"⏱️  Pipeline is {diff:.2f}s slower on average (expected due to multi-agent orchestration)")
        
        if summary['pipeline_stats']['avg_score'] >= 7:
            print(f"✅ Pipeline produces high-quality content (avg score: {summary['pipeline_stats']['avg_score']:.1f}/10)")
        elif summary['pipeline_stats']['avg_score'] >= 6:
            print(f"✓  Pipeline produces acceptable content (avg score: {summary['pipeline_stats']['avg_score']:.1f}/10)")
        else:
            print(f"⚠️  Pipeline needs improvement (avg score: {summary['pipeline_stats']['avg_score']:.1f}/10)")
        
        if summary['pipeline_stats']['total_retries'] > 0:
            print(f"🔄 Pipeline self-corrected {summary['pipeline_stats']['total_retries']} times (quality control working)")
        
        print("\n📝 Next Steps:")
        print("   1. Review individual outputs in results/pipeline/ and results/baseline/")
        print("   2. Compare content quality subjectively")
        print("   3. Analyze which approach better maintains character voice")
        print("   4. Evaluate engagement potential of each output")
        
        print("\n" + "=" * 80)


def main():
    """Run the full comparison suite."""
    print("🚀 NARRATIVE ENGINE POC - COMPARISON TEST")
    print("=" * 80)
    
    # Initialize runner
    runner = ComparisonRunner()
    
    # Load test inputs
    test_inputs = runner.load_test_inputs()
    print(f"\n✅ Loaded {len(test_inputs)} test cases:")
    for i, test in enumerate(test_inputs, 1):
        print(f"   {i}. {test['filename']} (Topic: {test['topic']})")
    
    input("\n⏸️  Press Enter to start the comparison run...")
    
    # Run comparison
    results = runner.run_comparison(test_inputs, save_individual=True)
    
    # Save report
    report_path = runner.save_comparison_report(results)
    
    # Print summary
    runner.print_summary(results)
    
    print(f"\n✅ Comparison complete! Full report saved to: {report_path}")


if __name__ == "__main__":
    main()
