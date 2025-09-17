"""Question bank service for managing Excel interview questions."""

import json
from typing import Dict, List, Optional
from ..models.interview import QuestionCategory, DifficultyLevel


class QuestionBankService:
    """Service for managing the question bank."""
    
    def __init__(self):
        self.questions = self._initialize_question_bank()
    
    def _initialize_question_bank(self) -> Dict:
        """Initialize the question bank with predefined questions."""
        
        return {
            QuestionCategory.BASIC_OPERATIONS.value: {
                DifficultyLevel.BEGINNER.value: [
                    {
                        "question_id": "basic_001",
                        "question_text": "How would you create a simple budget spreadsheet in Excel? What are the key components you would include?",
                        "expected_keywords": ["cells", "columns", "rows", "formulas", "sum", "formatting"],
                        "evaluation_criteria": {
                            "technical_accuracy": "Understanding of basic Excel structure and formulas",
                            "problem_solving": "Logical approach to organizing financial data"
                        },
                        "follow_up_questions": [
                            "How would you make this budget dynamic and easy to update?",
                            "What formatting would you apply to make it professional?"
                        ],
                        "sample_answers": [
                            "I would create columns for categories like Income, Expenses, and create formulas to calculate totals using SUM functions."
                        ]
                    },
                    {
                        "question_id": "basic_002",
                        "question_text": "Explain the difference between relative and absolute cell references in Excel. When would you use each?",
                        "expected_keywords": ["relative", "absolute", "cell references", "$", "copy", "paste"],
                        "evaluation_criteria": {
                            "technical_accuracy": "Clear understanding of cell reference types",
                            "practical_application": "Knowledge of when to use each type"
                        },
                        "follow_up_questions": [
                            "Can you give an example of when absolute references are essential?",
                            "How do mixed references work?"
                        ],
                        "sample_answers": [
                            "Relative references change when copied, absolute references stay fixed. Use absolute when referencing a constant value like tax rate."
                        ]
                    }
                ],
                DifficultyLevel.INTERMEDIATE.value: [
                    {
                        "question_id": "basic_003",
                        "question_text": "You have a dataset with 1000 rows of sales data. How would you efficiently clean and organize this data for analysis?",
                        "expected_keywords": ["data cleaning", "filters", "sort", "remove duplicates", "text to columns", "find and replace"],
                        "evaluation_criteria": {
                            "technical_accuracy": "Knowledge of data cleaning techniques",
                            "efficiency": "Understanding of Excel's data manipulation tools"
                        },
                        "follow_up_questions": [
                            "How would you handle missing values?",
                            "What if the data has inconsistent formatting?"
                        ],
                        "sample_answers": [
                            "I would use filters to identify issues, remove duplicates, use Text to Columns for inconsistent data, and apply consistent formatting."
                        ]
                    }
                ]
            },
            QuestionCategory.FORMULAS_FUNCTIONS.value: {
                DifficultyLevel.BEGINNER.value: [
                    {
                        "question_id": "formula_001",
                        "question_text": "Explain the VLOOKUP function and provide a practical example of when you would use it.",
                        "expected_keywords": ["vlookup", "lookup value", "table array", "column index", "range lookup"],
                        "evaluation_criteria": {
                            "technical_accuracy": "Understanding of VLOOKUP syntax and parameters",
                            "practical_application": "Real-world use case knowledge"
                        },
                        "follow_up_questions": [
                            "What are the limitations of VLOOKUP?",
                            "How would you handle errors in VLOOKUP?"
                        ],
                        "sample_answers": [
                            "VLOOKUP searches for a value in the first column of a table and returns a value from another column. I'd use it to find employee details from an ID."
                        ]
                    }
                ],
                DifficultyLevel.INTERMEDIATE.value: [
                    {
                        "question_id": "formula_002",
                        "question_text": "You need to calculate the top 10% of sales performers from a dataset. Which functions would you combine and how?",
                        "expected_keywords": ["percentile", "rank", "large", "index", "match", "array formulas"],
                        "evaluation_criteria": {
                            "technical_accuracy": "Knowledge of statistical functions",
                            "problem_solving": "Ability to combine functions for complex analysis"
                        },
                        "follow_up_questions": [
                            "How would you make this dynamic if the dataset changes?",
                            "What if you wanted the bottom 10% instead?"
                        ],
                        "sample_answers": [
                            "I would use PERCENTILE to find the 90th percentile threshold, then use LARGE or RANK functions to identify top performers."
                        ]
                    }
                ],
                DifficultyLevel.ADVANCED.value: [
                    {
                        "question_id": "formula_003",
                        "question_text": "Create a formula that calculates a weighted average where weights are in a separate table and the calculation needs to be dynamic based on product categories.",
                        "expected_keywords": ["sumproduct", "index", "match", "array formulas", "dynamic references"],
                        "evaluation_criteria": {
                            "technical_accuracy": "Advanced formula knowledge",
                            "complexity": "Ability to handle multi-table calculations"
                        },
                        "follow_up_questions": [
                            "How would you optimize this for performance with large datasets?",
                            "What if the weight table structure changes?"
                        ],
                        "sample_answers": [
                            "I would use SUMPRODUCT with INDEX/MATCH to dynamically reference weights based on product category, creating a flexible weighted average calculation."
                        ]
                    }
                ]
            },
            QuestionCategory.DATA_ANALYSIS.value: {
                DifficultyLevel.INTERMEDIATE.value: [
                    {
                        "question_id": "analysis_001",
                        "question_text": "You have quarterly sales data for multiple regions. How would you create a pivot table to analyze trends and what insights would you look for?",
                        "expected_keywords": ["pivot table", "rows", "columns", "values", "filters", "trends", "insights"],
                        "evaluation_criteria": {
                            "technical_accuracy": "Pivot table creation and configuration",
                            "analytical_thinking": "Understanding of what insights to extract"
                        },
                        "follow_up_questions": [
                            "How would you format the pivot table for presentation?",
                            "What if you needed to drill down into specific regions?"
                        ],
                        "sample_answers": [
                            "I would create a pivot table with quarters as columns, regions as rows, and sales as values. I'd look for seasonal patterns, regional performance differences, and growth trends."
                        ]
                    }
                ],
                DifficultyLevel.ADVANCED.value: [
                    {
                        "question_id": "analysis_002",
                        "question_text": "Describe how you would use Excel to perform a cohort analysis for customer retention. What data would you need and how would you structure the analysis?",
                        "expected_keywords": ["cohort analysis", "customer retention", "date functions", "pivot tables", "conditional formatting"],
                        "evaluation_criteria": {
                            "technical_accuracy": "Understanding of cohort analysis methodology",
                            "data_structure": "Knowledge of required data and organization"
                        },
                        "follow_up_questions": [
                            "How would you visualize the results?",
                            "What if you had missing data points?"
                        ],
                        "sample_answers": [
                            "I would need customer ID, first purchase date, and subsequent purchase dates. I'd create cohorts by first purchase month and track retention rates over time using pivot tables."
                        ]
                    }
                ]
            },
            QuestionCategory.ADVANCED_FEATURES.value: {
                DifficultyLevel.ADVANCED.value: [
                    {
                        "question_id": "advanced_001",
                        "question_text": "Explain how you would use Excel's Power Query to clean and transform data from multiple sources. What are the advantages over traditional methods?",
                        "expected_keywords": ["power query", "data transformation", "multiple sources", "mashup", "automation"],
                        "evaluation_criteria": {
                            "technical_accuracy": "Understanding of Power Query capabilities",
                            "efficiency": "Knowledge of advantages over manual methods"
                        },
                        "follow_up_questions": [
                            "How would you handle data refresh automation?",
                            "What if the source data structure changes?"
                        ],
                        "sample_answers": [
                            "Power Query allows me to connect to multiple data sources, apply transformations, and create reusable queries. It's more efficient than manual cleaning and automatically handles data refresh."
                        ]
                    }
                ],
                DifficultyLevel.EXPERT.value: [
                    {
                        "question_id": "advanced_002",
                        "question_text": "Design a solution using Excel's Power Pivot to create a data model that connects sales, customer, and product tables. How would you create meaningful relationships and calculated fields?",
                        "expected_keywords": ["power pivot", "data model", "relationships", "calculated fields", "dax", "measures"],
                        "evaluation_criteria": {
                            "technical_accuracy": "Advanced Power Pivot knowledge",
                            "data_modeling": "Understanding of relational data concepts"
                        },
                        "follow_up_questions": [
                            "How would you optimize the model for performance?",
                            "What DAX functions would you use for complex calculations?"
                        ],
                        "sample_answers": [
                            "I would create relationships between tables using common keys, define calculated fields using DAX for business metrics, and create measures for dynamic calculations in pivot tables."
                        ]
                    }
                ]
            },
            QuestionCategory.SCENARIO_BASED.value: {
                DifficultyLevel.INTERMEDIATE.value: [
                    {
                        "question_id": "scenario_001",
                        "question_text": "You're analyzing a company's expense report. The data includes employee names, departments, expense categories, and amounts. How would you identify potential anomalies or policy violations?",
                        "expected_keywords": ["conditional formatting", "filters", "pivot tables", "statistical functions", "outliers"],
                        "evaluation_criteria": {
                            "problem_solving": "Logical approach to anomaly detection",
                            "technical_implementation": "Use of appropriate Excel tools"
                        },
                        "follow_up_questions": [
                            "How would you create an automated report for management?",
                            "What if you needed to track trends over time?"
                        ],
                        "sample_answers": [
                            "I would use conditional formatting to highlight unusual amounts, create pivot tables to compare department averages, and use statistical functions to identify outliers beyond standard deviations."
                        ]
                    }
                ],
                DifficultyLevel.ADVANCED.value: [
                    {
                        "question_id": "scenario_002",
                        "question_text": "You need to create a dynamic dashboard that shows real-time KPIs for a retail business. The data comes from multiple systems and needs to update automatically. How would you approach this?",
                        "expected_keywords": ["dashboard", "kpis", "real-time", "data connections", "charts", "conditional formatting"],
                        "evaluation_criteria": {
                            "system_design": "Understanding of dashboard architecture",
                            "automation": "Knowledge of real-time data integration"
                        },
                        "follow_up_questions": [
                            "How would you handle data refresh failures?",
                            "What visualization techniques would you use?"
                        ],
                        "sample_answers": [
                            "I would use Power Query to connect to data sources, create a data model with Power Pivot, and build interactive charts and KPIs that refresh automatically with conditional formatting for alerts."
                        ]
                    }
                ]
            }
        }
    
    async def get_question(
        self, 
        category: str, 
        difficulty: str, 
        exclude_questions: List[str] = None
    ) -> Optional[Dict]:
        """Get a question from the bank."""
        
        exclude_questions = exclude_questions or []
        
        if category not in self.questions:
            return None
        
        if difficulty not in self.questions[category]:
            return None
        
        available_questions = [
            q for q in self.questions[category][difficulty] 
            if q["question_id"] not in exclude_questions
        ]
        
        if not available_questions:
            return None
        
        # For now, return the first available question
        # In a real system, you might want to randomize or use more sophisticated selection
        return available_questions[0]
    
    async def get_question_by_id(self, question_id: str) -> Optional[Dict]:
        """Get a specific question by ID."""
        
        for category in self.questions.values():
            for difficulty_questions in category.values():
                for question in difficulty_questions:
                    if question["question_id"] == question_id:
                        return question
        
        return None
    
    def get_all_questions(self) -> Dict:
        """Get all questions in the bank."""
        return self.questions
