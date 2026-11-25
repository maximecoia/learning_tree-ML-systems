/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ops.c                                              :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: mcoia <mcoia@student.42.fr>                +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/23 13:56:29 by mcoia             #+#    #+#             */
/*   Updated: 2026/10/23 13:56:29 by mcoia            ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

/*
 * swap: sa or sb.
 *
 * The two elements on top change places. With fewer than two elements,
 * nothing moves. [2 1 3] becomes [1 2 3].
 */
static void	swap(t_stack *stack)
{
	int	old_top;

	if (stack->size < 2)
		return ;
	old_top = stack->values[0];
	stack->values[0] = stack->values[1];
	stack->values[1] = old_top;
}

/*
 * push: pa or pb.
 *
 * The top of from becomes the top of to: from holds one element less, to
 * one more, the others of each in their order. The array of to has room
 * for it. With from empty, nothing moves.
 * from [1 2 3] and to [9] become [2 3] and [1 9]; from [1] and to [9 8]
 * become [] and [1 9 8].
 */
static void	push(t_stack *from, t_stack *to)
{
	int	i;

	if (from->size == 0)
		return ;
	i = to->size;
	while (i > 0)
	{
		to->values[i] = to->values[i - 1];
		i--;
	}
	to->values[0] = from->values[0];
	to->size++;
	i = 1;
	while (i < from->size)
	{
		from->values[i - 1] = from->values[i];
		i++;
	}
	from->size--;
}

/*
 * rotate: ra or rb.
 *
 * Every element moves one place up, and the top goes to the bottom. With
 * fewer than two elements, nothing moves. [1 2 3] becomes [2 3 1].
 */
static void	rotate(t_stack *stack)
{
	int	old_top;
	int	i;

	if (stack->size < 2)
		return ;
	old_top = stack->values[0];
	i = 1;
	while (i < stack->size)
	{
		stack->values[i - 1] = stack->values[i];
		i++;
	}
	stack->values[stack->size - 1] = old_top;
}

/*
 * reverse_rotate: rra or rrb.
 *
 * Every element moves one place down, and the bottom comes back to the
 * top. With fewer than two elements, nothing moves. [1 2 3] becomes
 * [3 1 2].
 */
static void	reverse_rotate(t_stack *stack)
{
	int	old_bottom;
	int	i;

	if (stack->size < 2)
		return ;
	old_bottom = stack->values[stack->size - 1];
	i = stack->size - 1;
	while (i > 0)
	{
		stack->values[i] = stack->values[i - 1];
		i--;
	}
	stack->values[0] = old_bottom;
}

/*
 * apply_op: play one operation, then record it.
 *
 * Receives state and op, one of OP_SA to OP_RRR. Plays op on the stacks it
 * names, ss, rr and rrr on both, then records it once, with record_op. It
 * is the one way to move: the list printed cannot drift from the stacks.
 * On a = [2 1] and b empty, OP_PB gives a = [1], b = [2], "pb\n" in the
 * buffer, and op_counts[OP_PB] at 1. ss, rr and rrr count as one.
 */
void	apply_op(t_state *state, int op)
{
	if (op == OP_SA || op == OP_SS)
		swap(&state->a);
	if (op == OP_SB || op == OP_SS)
		swap(&state->b);
	if (op == OP_PA)
		push(&state->b, &state->a);
	if (op == OP_PB)
		push(&state->a, &state->b);
	if (op == OP_RA || op == OP_RR)
		rotate(&state->a);
	if (op == OP_RB || op == OP_RR)
		rotate(&state->b);
	if (op == OP_RRA || op == OP_RRR)
		reverse_rotate(&state->a);
	if (op == OP_RRB || op == OP_RRR)
		reverse_rotate(&state->b);
	record_op(state, op);
}
