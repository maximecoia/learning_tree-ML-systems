/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   small.c                                            :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: mcoia <mcoia@student.42.fr>                +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/23 13:56:29 by mcoia             #+#    #+#             */
/*   Updated: 2026/10/25 14:38:16 by mcoia            ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

/*
 * is_sorted: does the stack increase?
 *
 * Returns 1 when the stack increases from the top down, 0 otherwise. An
 * empty stack and a stack of one element are sorted. [0 1 2] gives 1;
 * [1 0 2] and [0 2 1] give 0.
 */
int	is_sorted(const t_stack *stack)
{
	int	i;

	i = 1;
	while (i < stack->size)
	{
		if (stack->values[i - 1] > stack->values[i])
			return (0);
		i++;
	}
	return (1);
}

/*
 * sort_three: two or three elements.
 *
 * Sorts a, of two or three elements, in two operations at most; a sorted
 * a gets none. [1 0] takes sa; [1 0 2] sa; [2 0 1] ra; [1 2 0] rra.
 * Only the elements a holds are read.
 */
static void	sort_three(t_state *state)
{
	int	*first;

	first = state->a.values;
	if (is_sorted(&state->a))
		return ;
	if (state->a.size == 2
		|| (first[0] > first[1] && first[1] < first[2] && first[0] < first[2]))
		apply_op(state, OP_SA);
	else if (first[0] > first[1] && first[1] > first[2])
	{
		apply_op(state, OP_SA);
		apply_op(state, OP_RRA);
	}
	else if (first[0] > first[1] && first[1] < first[2])
		apply_op(state, OP_RA);
	else if (first[0] < first[2])
	{
		apply_op(state, OP_SA);
		apply_op(state, OP_RA);
	}
	else
		apply_op(state, OP_RRA);
}

/*
 * min_position: where is the smallest?
 *
 * Returns the position of the smallest element of the stack, 0 for the
 * top: a position, not a value. The stack is not empty. [3 1 2] gives 1,
 * [4 3 2 1] gives 3.
 */
static int	min_position(const t_stack *stack)
{
	int	i;
	int	position_of_min;

	position_of_min = 0;
	i = 1;
	while (i < stack->size)
	{
		if (stack->values[i] < stack->values[position_of_min])
			position_of_min = i;
		i++;
	}
	return (position_of_min);
}

/*
 * sort_simple: minimum extraction.
 *
 * The simple strategy, and the adaptive sort of every stack of five
 * elements or fewer: sorts a, and leaves b empty. A sorted a gets no
 * operation. Five elements take ten operations at most.
 * On the ranks 1 3 0 4 2, 9 operations: ra ra pb ra ra pb rra pa pa.
 */
void	sort_simple(t_state *state)
{
	while (state->a.size > 3 && !is_sorted(&state->a))
	{
		rotate_a_by(state, cost_to_top(min_position(&state->a), state->a.size));
		apply_op(state, OP_PB);
	}
	sort_three(state);
	while (state->b.size > 0)
		apply_op(state, OP_PA);
}
