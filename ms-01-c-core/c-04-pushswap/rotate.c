/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   rotate.c                                           :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: mcoia <mcoia@student.42.fr>                +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/23 13:56:29 by mcoia             #+#    #+#             */
/*   Updated: 2026/10/25 17:59:11 by mcoia            ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

/*
 * cost_to_top: the shorter way up.
 *
 * Receives position, from 0 for the top, and size, the elements of the
 * stack. Returns the signed cost that brings the element at position to
 * the top in the fewest rotations: position times ra, or size - position
 * times rra, the rra count negative. A tie may go either way.
 * (1, 5) gives 1, (4, 5) gives -1, (3, 5) gives -2, (0, 3) gives 0.
 */
int	cost_to_top(int position, int size)
{
	if (position <= size - position)
		return (position);
	return (position - size);
}

/*
 * combined_cost: two costs played together.
 *
 * Receives two signed costs, for a and for b, and returns the number of
 * operations rotate_both_by plays for them: rr and rrr move both stacks
 * for one operation. (2, 1) gives 2, (-2, -3) gives 3, (2, -1) gives 3,
 * (0, -2) gives 2, (0, 0) gives 0.
 */
int	combined_cost(int cost_a, int cost_b)
{
	int	same_direction;

	same_direction = ((cost_a < 0) == (cost_b < 0));
	if (cost_a < 0)
		cost_a = -cost_a;
	if (cost_b < 0)
		cost_b = -cost_b;
	if (!same_direction)
		return (cost_a + cost_b);
	if (cost_a > cost_b)
		return (cost_a);
	return (cost_b);
}

/*
 * rotate_a_by: turn a by a cost.
 *
 * Plays cost times ra when cost is positive, -cost times rra when it is
 * negative, nothing at 0, each by apply_op. 2 plays ra ra; -1 plays rra.
 */
void	rotate_a_by(t_state *state, int cost)
{
	while (cost > 0)
	{
		apply_op(state, OP_RA);
		cost--;
	}
	while (cost < 0)
	{
		apply_op(state, OP_RRA);
		cost++;
	}
}

/*
 * rotate_b_by: turn b by a cost.
 *
 * As rotate_a_by, on b: rb and rrb. -2 plays rrb rrb; 3 plays rb rb rb.
 */
void	rotate_b_by(t_state *state, int cost)
{
	while (cost > 0)
	{
		apply_op(state, OP_RB);
		cost--;
	}
	while (cost < 0)
	{
		apply_op(state, OP_RRB);
		cost++;
	}
}

/*
 * rotate_both_by: turn both stacks.
 *
 * Turns a by cost_a and b by cost_b, in combined_cost(cost_a, cost_b)
 * operations: rr or rrr while both turn the same way, then each its rest.
 * (3, 1) plays rr ra ra; (-2, -3) plays rrr rrr rrb; (2, -1) plays
 * ra ra rrb; (0, 0) plays nothing.
 */
void	rotate_both_by(t_state *state, int cost_a, int cost_b)
{
	while (cost_a > 0 && cost_b > 0)
	{
		apply_op(state, OP_RR);
		cost_a--;
		cost_b--;
	}
	while (cost_a < 0 && cost_b < 0)
	{
		apply_op(state, OP_RRR);
		cost_a++;
		cost_b++;
	}
	rotate_a_by(state, cost_a);
	rotate_b_by(state, cost_b);
}
