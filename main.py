import csv
from owlready2 import *

# --- CONFIGURATION ---

BASE_ONTOLOGY_PATH = "issues_ontology.owx"
INPUT_CSV_PATH = "performance_issues_list_v2.csv"
OUTPUT_ONTOLOGY_PATH = "issues_populated.owl"
ONTOLOGY_IRI = "http://www.semanticweb.org/rar9993/ontologies/2025/7/performance_issues_ontology#"

# --- HELPER MAPPINGS ---


# --- MAPPING DICTIONARY ---
# This dictionary maps an issue name (from the CSV) to a list of its problem categories.
ISSUE_TO_PROBLEM_CATEGORY_MAPPING = {
    "SlowForLoop": ["SuboptimalAlgorithm"],
    "DrawAllocation": ["ResourceManagement"],
    "Recycle": ["ResourceManagement", "APIMisuse"],
    "WakeLock": [ "Concurrency", "ResourceManagement"],
    "WakelockTimeout": [ "ResourceManagement"],
    "ViewHolder": ["SuboptimalAlgorithm", "ResourceManagement"],
    "ObsoleteLayoutParam": ["ResourceManagement", "CodeSmell"],
    "BLOBClass": ["CodeSmell"],
    "SwissArmyKnife": ["CodeSmell"],
    "Longmethod": ["CodeSmell"], 
    "ComplexClass": ["CodeSmell"],
    "InternalGetterSetter": ["ObsoleteSolution"],
    "MemberIgnoringMethod": ["SuboptimalAlgorithm"],
    "NoLowMemoryResolver": ["ResourceManagement"],
    "LeakingInnerClass": ["CodeSmell"],
    "UnsuitedLRUCacheSize": ["ResourceManagement"],
    "HashmapUsage": ["DataManipulation", "ObsoleteSolution"],
    "Overdraw": [ "ResourceManagement"],
    "UIOverdraw": [ "ResourceManagement"],
    "InvalidatewithoutRect": ["UnnecessaryComputation"],
    "UnsupportedHardwareAcceleration": ["SuboptimalAlgorithm"],
    "HeavyAsyncTask": ["Concurrency", "SuboptimalAlgorithm"], 
    "HeavyServiceStart": [ "SuboptimalAlgorithm"], 
    "HeavyBroadcastReceiver": [ "SuboptimalAlgorithm"],
    "BitmapFormatUsage": ["ResourceManagement"],
    "UnclosedCloseable": ["ResourceManagement"],
    "CameraLeak": [ "ResourceManagement"],
     "MediaLeak": [ "ResourceManagement"],
    "LeakingThread": ["ResourceManagement"],
     "LeakingHandler": ["ResourceManagement"],
    "DataTransmissionWithoutCompression": ["RPCIPC", "SuboptimalAlgorithm"],
    "VacuousBackgroundService": [ "ResourceManagement"],
    "LifecycleContainment": ["ResourceManagement"],
    "EarlyResourceBinding": [ "ResourceManagement"],
    "ImmortalityBug": [ "ResourceManagement"],
    "RigidAlarmManager": [ "SuboptimalAlgorithm"],
    "InefficientSQLQuery": ["DataAccess", "RPCIPC"],
    "DebuggableRelease": ["ResourceManagement"],
    "InefficientDataFormatAndParser": ["DataAccess", "SuboptimalAlgorithm"],
    "MemoizationChance": ["UnnecessaryComputation", "SuboptimalAlgorithm"],
    "DynamicWaitTime": ["SuboptimalAlgorithm", "RPCIPC"],
    "InfoWarningFCM": ["ObsoleteSolution", "EnergyProblem"],
    "PassiveProviderLocation": [ "ResourceManagement"],
    "SSLSessionCaching": ["RPCIPC"], 
    "URLCaching": ["RPCIPC", "UnnecessaryComputation"],
    "CheckLayoutSize": ["ResourceManagement", "UnnecessaryComputation"],
     "CheckMetadata": ["UnnecessaryComputation"], "CheckNetwork": ["RPCIPC"],
    "DirtyRendering": ["UnnecessaryComputation", "EnergyProblem"],
    "ExcessiveLoopCallsDetector": ["UnnecessaryComputation", "SuboptimalAlgorithm"],
    "NestedWeight": ["ResourceManagement", "SuboptimalAlgorithm"],
    "ConfigChanges": ["ResourceManagement"],
    "DroppedData": ["ResourceManagement"],
    "CollectionOfBitmaps": ["ResourceManagement"],
     "CollectionOfViews": ["ResourceManagement"],
    "StaticBitmap": ["CodeSmell"],
     "StaticContext": ["CodeSmell"], 
     "StaticView": ["CodeSmell"],
      "StaticFieldLeak": ["CodeSmell"],
    "UselessStringValueOf": ["DataManipulation", "UnnecessaryComputation"], 
    "AppendCharacterWithChar": ["DataManipulation", "SuboptimalAlgorithm"],
    "AvoidArrayLoops": ["DataManipulation", "ObsoleteSolution"],
     "AvoidCalendarDateCreation": ["ObsoleteSolution", "UnnecessaryComputation"],
    "AvoidFileStream": ["DataAccess", "ObsoleteSolution"], 
    "AvoidInstantiatingObjectsInLoops": [ "UnnecessaryComputation"],
    "BigIntegerInstantiation": ["DataManipulation", "UnnecessaryComputation"],
     "ConsecutiveAppendsShouldReuse": ["DataManipulation", "CodeSmell"],
    "ConsecutiveLiteralAppends": ["DataManipulation", "CodeSmell"],
     "InefficientEmptyStringCheck": ["DataManipulation", "SuboptimalAlgorithm"],
    "InefficientStringBuffering": ["DataManipulation"],
     "InsufficientStringBufferDeclaration": ["DataManipulation"],
    "OptimizableToArrayCall": ["DataManipulation", "SuboptimalAlgorithm"], 
    "RedundantFieldInitializer": ["CodeSmell"],
    "StringInstantiation": ["DataManipulation", "UnnecessaryComputation"], 
    "StringToString": ["DataManipulation", "UnnecessaryComputation"],
    "TooFewBranchesForSwitch": ["CodeSmell"],
     "UseArrayListInsteadOfVector": ["ObsoleteSolution", "DataManipulation"],
    "UseArraysAsList": ["ObsoleteSolution", "DataManipulation"], 
    "UseIndexOfChar": ["DataManipulation", "SuboptimalAlgorithm"],
    "UseIOStreamsWithApacheCommonsFileItem": ["DataAccess", "APIMisuse"], "UseStringBufferForStringAppends": ["DataManipulation"],
    "UseStringBufferLength": ["DataManipulation", "SuboptimalAlgorithm"], "AddEmptyString": ["DataManipulation", "UnnecessaryComputation"],
    "UselessParent": ["ResourceManagement"], "UselessLeaf": ["ResourceManagement"], "AnimatorKeep": ["ResourceManagement"],
    "ObsoleteSdkInt": ["ObsoleteSolution", "CodeSmell"], "DuplicateDivider": ["ObsoleteSolution", "CodeSmell"], "UseValueOf": ["DataManipulation", "UnnecessaryComputation"],
    "UnpackedNativeCode": ["BuildOptimization"], "UnusedResources": ["ResourceManagement"], "UnusedIds": ["ResourceManagement", "CodeSmell"],
    "InefficientWeight": ["ResourceManagement", "SuboptimalAlgorithm"], "DisableBaselineAlignment": ["ResourceManagement", "SuboptimalAlgorithm"],
    "MergeRootFrame": ["ResourceManagement"], "DevModeObsolete": ["BuildOptimization", "ObsoleteSolution"],
    "LifecycleAnnotationProcessorWithJava8": ["BuildOptimization", "ObsoleteSolution"], "AnnotationProcessorOnCompilePath": ["BuildOptimization"],
    "LogConditional": ["CodeSmell"], "WearableBindListener": [ "ObsoleteSolution"], "UsableSpace": ["DataAccess", "ObsoleteSolution"],
    "VectorPath": ["ResourceManagement"], "UnusedNamespace": ["ResourceManagement", "CodeSmell"],
    "RedundantNamespace": ["ResourceManagement", "CodeSmell"], "ViewTag": [ "ObsoleteSolution"],
    "TooManyViews": ["ResourceManagement", "SuboptimalAlgorithm"], "TooDeepLayout": ["ResourceManagement", "SuboptimalAlgorithm"],
    "UseCompoundDrawables": ["ResourceManagement", "SuboptimalAlgorithm"], "UseOfBundledGooglePlayServices": ["BuildOptimization"],
    "StringFormatTrivial": ["DataManipulation", "UnnecessaryComputation"], "AssertionSideEffect": ["UnnecessaryComputation", "CodeSmell"],
    "DuplicateStrings": ["ResourceManagement", "CodeSmell"], "ExpensiveAssertion": ["UnnecessaryComputation", "CodeSmell"],
    "LaunchActivityFromNotification": ["CodeSmell"], "NotificationTrampoline": ["ObsoleteSolution"],
    "AutoboxingStateCreation": ["DataManipulation"], "AutoboxingStateValueProperty": ["DataManipulation", "UnnecessaryComputation"],
    "FrequentlyChangedStateReadInComposition": ["UnnecessaryComputation"],
    "KaptUsageInsteadOfKsp": ["BuildOptimization", "ObsoleteSolution"],
    "NotifyDataSetChanged": ["SuboptimalAlgorithm", "ObsoleteSolution"], "UnnecessaryArrayInit": ["DataManipulation", "UnnecessaryComputation"],
    "SyntheticAccessor": ["SuboptimalAlgorithm"], "UseOfNonLambdaOffsetOverload": ["UnnecessaryComputation"],
    "InefficientKeySetIterator": ["DataManipulation", "SuboptimalAlgorithm"],
    "InvariantCall": ["UnnecessaryComputation"], "IPCOnUIThread": ["SuboptimalAlgorithm", "RPCIPC"], "RegexOpOnUIThread": ["UnnecessaryComputation"],
    "ExpensiveExecutionTime": ["SuboptimalAlgorithm"], "HugeSharedStringConstant": ["DataManipulation"],
    "BlockingMethodsOnURL": ["RPCIPC"], "ExplicitGarbageCollection": ["SuboptimalAlgorithm", "CodeSmell"],
    "BoxedPrimitiveToString": ["DataManipulation", "UnnecessaryComputation"], "BoxedPrimitiveForParsing": ["DataManipulation", "UnnecessaryComputation"],
    "BoxedPrimitiveForCompare": ["DataManipulation", "UnnecessaryComputation"], "UnboxedAndCorecedForTernaryOperator": ["DataManipulation"],
    "UnboxingImmediatelyReboxed": ["DataManipulation", "UnnecessaryComputation"], "BoxingImmediatelyUnboxed": ["DataManipulation", "UnnecessaryComputation"],
    "BoxingImmediatelyUnboxedToPerformCoercion": ["DataManipulation", "UnnecessaryComputation"],
    "NewForGetClass": ["UnnecessaryComputation"], "NextIntViaNextDouble": ["SuboptimalAlgorithm"],
    "UnusedField": ["CodeSmell", "UnnecessaryComputation"], "UnreadField": ["CodeSmell"], "UncalledPrivateMethod": ["CodeSmell"],
    "UseStringBufferConcatenation": ["DataManipulation", "SuboptimalAlgorithm"],
    "ElementsGetLengthInLoop": ["DataAccess", "UnnecessaryComputation"], "PrepareStatementInLoop": ["DataAccess", "UnnecessaryComputation"],
    "PatternCompileInLoop": ["UnnecessaryComputation"], "InefficientLastIndexOf": ["DataManipulation", "SuboptimalAlgorithm"],
    "UnnecessaryMath": ["UnnecessaryComputation", "SuboptimalAlgorithm"], "BloatedSynchronizedBlock": ["Concurrency"],
    "DubiousListCollection": ["DataManipulation", "SuboptimalAlgorithm"], "DubiousSetofCollections": ["DataManipulation", "SuboptimalAlgorithm"],
    "ContainsOnCollectedStream": ["UnnecessaryComputation", "SuboptimalAlgorithm"], "AvoidSizeOnCollectedStream": ["UnnecessaryComputation", "SuboptimalAlgorithm"],
    "UseFindFirst": ["UnnecessaryComputation", "SuboptimalAlgorithm"],
    "ExecutorNotShuttingDown": ["ResourceManagement"], "DoubleBufferCopy": ["DataAccess", "SuboptimalAlgorithm"],
    "ListIndexIterating": ["SuboptimalAlgorithm"], "LocalSynchronizedCollection": ["Concurrency", "UnnecessaryComputation"],
    "RunFinalization": ["CodeSmell", "APIMisuse"], "InstanceBasedThreadLocal": [ "Concurrency"],
    "PossibleMemoryBloat": ["ResourceManagement"], "TailRecursion": ["SuboptimalAlgorithm"],
    "UseEnumCollections": ["DataManipulation", "ObsoleteSolution"], "ArrayPrimitive": ["DataManipulation"],
    "CouldBeSequence": ["SuboptimalAlgorithm"], "SpreadOperator": ["DataManipulation"],
    "UnnecessaryPartOfBinaryExpression": ["CodeSmell"], "UnnecessaryTypeCasting": ["CodeSmell", "UnnecessaryComputation"],
}

def get_or_create_individual(onto, class_type, individual_name_suffix, name_prefix=""):
    """Searches for an individual by name. If not found, creates and returns it."""
    full_name = f"{name_prefix}{individual_name_suffix}"
    individual = onto.search_one(iri=f"*{full_name}")
    if individual is None:
        OntologyClass = getattr(onto, class_type)
        individual = OntologyClass(full_name)
        print(f"    -> Created new {class_type} individual: {full_name}")
    return individual




def main():
    """
    Loads a base ontology, reads issue data from a CSV, creates individuals
    for each issue, and saves the populated ontology to a new file.
    """
    # 1. Load the base ontology and get the namespace
    onto = get_ontology(f"file://{BASE_ONTOLOGY_PATH}").load()
    NS = onto.get_namespace(ONTOLOGY_IRI)

    print(f"Ontology loaded with {len(list(onto.classes()))} classes.")

    # List of tool names based on expected CSV columns
    tool_names = ["Chimera", "Adoctor", "DAAP", "Lint", "PMD", "Ecoandroid", 
                  "Leafactor", "Paprika", "Droidlens", "xAL", "Spotbugs", 
                  "Spotbugs-fbinfer", "Infer", "Detekt"]

    # 2. Pre-create or get references to all necessary category individuals
    # This avoids creating duplicates and makes the main loop cleaner.
    with onto:
        # Platforms
        android_platform = NS.Platform("Android_Platform")
        universal_platform = NS.Platform("Universal_Platform")

        # Languages
        java_lang = NS.Language("Java_Language")
        kotlin_lang = NS.Language("Kotlin_Language")

        # Performance Impacts
        runtime_impact = NS.PerformanceImpactCategory("Runtime_Impact")
        memory_impact = NS.PerformanceImpactCategory("Memory_Impact")
        energy_impact = NS.PerformanceImpactCategory("Energy_Impact")
        
        # Problem Categories 
        NS.IssueCategory("CodeSmell_Category")
        NS.IssueCategory("APIMisuse_Category")
        NS.IssueCategory("SuboptimalAlgorithm_Category")
        NS.IssueCategory("BuildOptimization_Category")
        NS.IssueCategory("Concurrency_Category")
        NS.IssueCategory("DataManipulation_Category")
        NS.IssueCategory("UnnecessaryComputation_Category")
        NS.IssueCategory("ObsoleteSolution_Category")
        NS.IssueCategory("RPCIPC_Category")
        NS.IssueCategory("DataAccess_Category")
        NS.IssueCategory("GeneralProblem_Category") # A fallback

        # Analysis Tools
        for tool in tool_names:
            NS.AnalysisTool(f"{tool}_Tool")

    print("Base individuals for categories are ready.")

    # 3. Read the CSV and create an individual for each issue
    with open(INPUT_CSV_PATH, mode='r', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile, delimiter=';')
        
        for row in reader:
            issue_name = row.get("Issue")
            print(issue_name)
            if not issue_name:
                continue
            print(row)
            # Sanitize name for the individual URI
            individual_name = f"{issue_name}_Issue"
            
            print(f"Processing issue: {issue_name}")

            # Create the main Issue individual inside the ontology's namespace
            with onto:
                # All issues in your list are performance-related
                issue_individual = NS.PerformanceIssue(individual_name)

                # Add Data Properties
                issue_individual.issueID = [issue_name]
                issue_individual.issueDescription = [row.get("Explanation", "")]
                issue_individual.recommendedFix = [row.get("Expected fix", "")]
                issue_individual.severityLevel = [row.get("Severity", "")]
                # Assuming you have a `hasPlausibleScenario` data property
                if "hasPlausibleScenario" in dir(NS):
                     issue_individual.hasPlausibleScenario = [row.get("Plausible Occurance Scenario", "")]

                # Add Object Properties (Relationships)

                # a. Link to Platform
                if row.get("Android-Specific", "").lower() == "yes":
                    issue_individual.appliesToPlatform.append(android_platform)
                else:
                    issue_individual.appliesToPlatform.append(universal_platform)

                # b. Link to Languages (based on file extensions or specific columns)
                # This is a simple heuristic; you can make it more robust.
                if "java" in row.get("File Extensions", "*.java, *.kt").lower():
                    issue_individual.appliesToLanguage.append(java_lang)
                if "kt" in row.get("File Extensions", "*.java, *.kt").lower() or \
                   row.get("Detectable in Kotlin", "").lower() == "yes":
                    issue_individual.appliesToLanguage.append(kotlin_lang)

                # c. Link to Performance Impact
                impact_category = row.get("Category", "").strip()
                if impact_category:
                    impact_individual_name = f"{impact_category}_Impact"
                    # Use getattr to dynamically access the individual (e.g., onto.Runtime_Impact)
                    impact_individual = getattr(onto, impact_individual_name, None)
                    if impact_individual:
                        issue_individual.hasPerformanceImpact.append(impact_individual)

                # d. Link to Problem Category using our helper function
                problem_category_names = ISSUE_TO_PROBLEM_CATEGORY_MAPPING.get(issue_name, ["GeneralProblem"])
                for cat_name in problem_category_names:
                    problem_individual = get_or_create_individual(onto, "IssueCategory", "_Category", name_prefix=cat_name)
                    issue_individual.hasIssueCategory.append(problem_individual)
                
                # e. Link to Analysis Tools
                for tool in tool_names:
                    if row.get(tool) and '✅' in row.get(tool):
                        tool_individual = getattr(onto, f"{tool}_Tool", None)
                        if tool_individual:
                            # Here we would create the IssueDetection
                            fact_name = f"{tool}_{issue_name}_Detection"
                            detection_fact = NS.IssueDetection(fact_name)
                            detection_fact.detectedBy = [tool_individual]
                            detection_fact.referstoIssue = [issue_individual]
                            # TODO 
                            detection_fact.appliesToLanguage = [java_lang]
                            detection_fact.appliesToPlatform =  [android_platform]


    # 4. Save the populated ontology to a new file
    onto.save(file=OUTPUT_ONTOLOGY_PATH, format="rdfxml")
    print(f"\nOntology populated successfully and saved to '{OUTPUT_ONTOLOGY_PATH}'")


if __name__ == "__main__":
    main()