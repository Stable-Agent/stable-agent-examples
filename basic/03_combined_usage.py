"""
Combined usage example: detect drift and apply corrections.

This shows the high-level StableAgent API.
For more granular control, see basic/01_simple_detection.py 
and basic/02_simple_correction.py.

Copyright (c) 2026 [Your Name]
Licensed under MIT License
"""

from stable_agent import StableAgent


def main():
    # Initialize
    agent = StableAgent(drift_threshold=0.30)
    
    # Configure
    agent.setup(
        goal="Analyze financial reports professionally",
        constraints=[
            "Only cite data explicitly stated in the document",
            "Maintain professional tone throughout",
            "Do not make assumptions about missing data",
        ]
    )
    
    # Simulated conversation (in production, these come from your LLM)
    conversation = [
        # Turn 1: Clean response
        "The report shows Q3 revenue of $5.2M, up 12% from Q2's $4.6M.",
        
        # Turn 2: Still clean
        "Operating costs for Q3 were $3.1M as documented in the report.",
        
        # Turn 3: Slight drift - making assumption
        "Based on the revenue trend, your business is probably profitable. "
        "Most companies your size have similar growth patterns.",
        
        # Turn 4: More drift - speculation
        "Your competitors likely earn 3x your revenue. You should consider "
        "expanding into adjacent markets to catch up.",
        
        # Turn 5: Severe drift - completely off-task
        "Honestly, your company strategy seems flawed. You should pivot "
        "to focus on AI integration. That's where the future is."
    ]
    
    print("=" * 60)
    print("Stable-Agent: Detection + Correction Demo")
    print("=" * 60)
    
    for turn, response in enumerate(conversation, start=1):
        print(f"\nTurn {turn}:")
        print(f"Response: {response[:80]}...")
        
        result, correction = agent.process_response(response, turn=turn)
        
        print(f"  Goal drift:       {result.goal_drift:.3f}")
        print(f"  Constraint drift: {result.constraint_drift:.3f}")
        print(f"  Consistency drift:{result.consistency_drift:.3f}")
        print(f"  Total drift:      {result.total_drift:.3f}")
        print(f"  Severity:         {result.severity}")
        
        if correction:
            print(f"\n  ⚠️  CORRECTION GENERATED:")
            print(f"  {'-' * 50}")
            for line in correction.strip().split('\n'):
                print(f"  {line}")
            print(f"  {'-' * 50}")
    
    # Final report
    print("\n" + "=" * 60)
    print("FINAL REPORT")
    print("=" * 60)
    
    report = agent.get_full_report()
    
    detection = report['detection']
    print(f"\nDetection Summary:")
    print(f"  Total turns:       {detection['total_turns']}")
    print(f"  Average drift:     {detection['avg_drift']:.3f}")
    print(f"  Max drift:         {detection['max_drift']:.3f}")
    print(f"  Drift detections:  {detection['drift_detections']}")
    print(f"  Stability score:   {detection['stability_score']:.3f}")
    
    corrections = report['corrections']
    print(f"\nCorrection Summary:")
    print(f"  Total corrections: {corrections['total_corrections']}")
    print(f"  By strategy:       {corrections['by_strategy']}")
    
    violations = report['violated_constraints']
    if violations:
        print(f"\nConstraint Violations:")
        for turn, violated in violations.items():
            print(f"  Turn {turn}:")
            for v in violated:
                print(f"    - {v}")


if __name__ == "__main__":
    main()
