class Node:
    """BinaryExpressionTree"""
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinaryExpressionTree:
    def __init__(self):
        self.root = None

    
    # Build tree from postfix
    def build_tree(self, postfix_expr, stack):
        tokens = postfix_expr.split()

        for token in tokens:
            # If operand -> push node
            if token.replace('.', '', 1).isdigit():
                node = Node(token)
                stack.push(node)

            # If operator -> pop two nodes
            elif token in ['+', '-', '*', '/']:
                node = Node(token)

                if not stack.is_empty():
                    node.right = stack.pop()
                else:
                    raise Exception("Error: Stack is empty (right operand missing)")

                if not stack.is_empty():
                    node.left = stack.pop()
                else:
                    raise Exception("Error: Stack is empty (left operand missing)")

                stack.push(node)

            else:
                raise Exception(f"Unsupported token: {token}")

        # Final tree
        if not stack.is_empty():
            self.root = stack.pop()
        else:
            raise Exception("Error: No tree created")

        if not stack.is_empty():
            raise Exception("Error: Unused tokens remain")

    # Recursive evaluation
    def evaluate(self):
        return self._evaluate_tree(self.root)

    def _evaluate_tree(self, node):
        # Leaf node
        if node.left is None and node.right is None:
            return float(node.value)

        # Recursive evaluation
        x = self._evaluate_tree(node.left)
        y = self._evaluate_tree(node.right)
        op = node.value

        if op == '+':
            return x + y
        elif op == '-':
            return x - y
        elif op == '*':
            return x * y
        elif op == '/':
            return x / y
        else:
            raise Exception(f"Invalid operator: {op}")

    # Inorder traversal (infix)
    def inorder(self):
        return self._inorder(self.root)

    def _inorder(self, node):
        if node is None:
            return ""

        # Leaf node
        if node.left is None and node.right is None:
            return node.value + " "

        return "(" + self._inorder(node.left) + node.value + " " + self._inorder(node.right) + ")"

    # Postorder traversal (postfix)
    def postorder(self):
        return self._postorder(self.root)

    def _postorder(self, node):
        if node is None:
            return ""

        return (
            self._postorder(node.left)
            + self._postorder(node.right)
            + node.value + " "
        )
