class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        evaluation = []
        operands = ["+","-","*","/"]
        for i in tokens:
            if i not in operands:
                evaluation.append(int(i))
            else:
                if i == "+":
                    y = evaluation.pop() + evaluation.pop()
                    evaluation.append(y)
                elif i == "-":
                    y = -1*evaluation.pop() + evaluation.pop()
                    evaluation.append(y)
                elif i == "*":
                    y = evaluation.pop()*evaluation.pop()
                    evaluation.append(y)
                else:
                    x = evaluation.pop()
                    y = evaluation.pop()/x
                    evaluation.append(int(y))
        return int(evaluation.pop())