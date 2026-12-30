# file where all the queries are stored 
import random


queries = [
    "What are the common clinical features of bronchiolitis in infants?",
    "What are the risk factors associated with severe bronchiolitis?",
    "How is bronchiolitis diagnosed in children under two years of age?",
    "What clinical signs indicate respiratory distress in an infant with bronchiolitis?",
    "What are the recommended management strategies for infants hospitalized with bronchiolitis?",
    "What are the common symptoms of community-acquired pneumonia in children?",
    "How can bacterial pneumonia be differentiated from viral pneumonia in pediatric patients?",
    "What clinical findings indicate severe pneumonia in children?",
    "What are the indications for hospitalization in children with pneumonia?",
   "What complications can develop from untreated pediatric pneumonia?",
    "What clinical signs are used to assess dehydration severity in children?",
    "How is mild-to-moderate dehydration managed in infants?",
    "What are the indications for intravenous fluid therapy in pediatric dehydration?",
    "How does severe dehydration affect electrolyte balance in children?",
    "What are the warning signs of hypovolemic shock in pediatric patients?",
    "What clinical findings help distinguish bronchiolitis from pneumonia in infants?",
    "What are the common causes of fever in infants younger than three months?",
    "How should respiratory distress be assessed in a child presenting with fever and cough?",
    "What factors increase the risk of hospitalization among infants with acute respiratory infections",
    "What clinical indicators suggest that a child requires immediate emergency intervention ?"
]

def n_random_queries(n):
    random_queries = random.sample(population=queries,k=n)
    return random_queries


