/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   adaptive.c                                         :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: mcoia <mcoia@student.42.fr>                +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/23 13:56:29 by mcoia             #+#    #+#             */
/*   Updated: 2026/10/25 17:42:29 by mcoia            ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

/*
 * keep_run: keep an increasing run in a.
 *
 * Receives state, a holding ranks, b empty. One sweep of a, exactly n
 * operations, n the size of a, keeps an increasing run in a and sends
 * every other element to b; a then increases from the top down.
 * On 0 1 4 2 3 5 7 6: ra ra ra pb pb ra ra pb, then a = [0 1 4 5 7] and
 * b = [6 3 2].
 */
static void	keep_run(t_state *state)
{
	int	remaining;
	int	last_kept;

	remaining = state->a.size - 1;
	last_kept = state->a.values[0];
	apply_op(state, OP_RA);
	while (remaining > 0)
	{
		if (state->a.values[0] > last_kept)
		{
			last_kept = state->a.values[0];
			apply_op(state, OP_RA);
		}
		else
			apply_op(state, OP_PB);
		remaining--;
	}
}

/*
 * target_position: where value comes back.
 *
 * Receives a, sorted up to a rotation, and value. Returns the position in
 * a of the element value must go right above: the smallest element larger
 * than value, or the minimum when nothing is larger.
 * In [0 1 4 5 7], 6 gives 4; in [4 5 7 0 1], 3 gives 0 and 9 gives 3.
 */
static int	target_position(const t_stack *a, int value)
{
	int	i;
	int	position_of_min;
	int	best_position;

	position_of_min = 0;
	best_position = -1;
	i = 0;
	while (i < a->size)
	{
		if (a->values[i] < a->values[position_of_min])
			position_of_min = i;
		if (a->values[i] > value
			&& (best_position == -1 || a->values[i] < a->values[best_position]))
			best_position = i;
		i++;
	}
	if (best_position == -1)
		return (position_of_min);
	return (best_position);
}

/*
 * find_cheapest: the cheapest element of b.
 *
 * Receives state, b not empty, and best_a and best_b, the addresses of two
 * ints. Finds the element of b whose return to a costs least, both
 * rotations counted as rotate_both_by plays them, the first of equal
 * costs; writes in *best_a the signed cost that brings its target in a to
 * the top, in *best_b the one that brings it to the top of b.
 * On a = [3 5 1 2] and b = [0 4]: 1 and 1, one rr.
 */
static void	find_cheapest(t_state *state, int *best_a, int *best_b)
{
	int	i;
	int	target;
	int	cost_a;
	int	cost_b;
	int	best_cost;

	best_cost = -1;
	i = 0;
	while (i < state->b.size)
	{
		cost_b = cost_to_top(i, state->b.size);
		target = target_position(&state->a, state->b.values[i]);
		cost_a = cost_to_top(target, state->a.size);
		if (best_cost == -1 || combined_cost(cost_a, cost_b) < best_cost)
		{
			best_cost = combined_cost(cost_a, cost_b);
			*best_a = cost_a;
			*best_b = cost_b;
		}
		i++;
	}
}

/*
 * sort_by_insertion: the sort of the low regime.
 *
 * Sorts a, holding ranks, and leaves b empty: keep_run, then the cheapest
 * element of b back above its target, turn after turn, until b is empty,
 * then the minimum to the top by the shorter way.
 * On 0 1 4 2 3 5 7 6, 16 operations: ra ra ra pb pb ra ra pb, rra pa,
 * rra rra pa, pa, rra rra.
 */
static void	sort_by_insertion(t_state *state)
{
	int	cost_a;
	int	cost_b;
	int	position_of_min;

	keep_run(state);
	while (state->b.size > 0)
	{
		find_cheapest(state, &cost_a, &cost_b);
		rotate_both_by(state, cost_a, cost_b);
		apply_op(state, OP_PA);
	}
	position_of_min = target_position(&state->a, -1);
	rotate_a_by(state, cost_to_top(position_of_min, state->a.size));
}

/*
 * sort_adaptive: one method per regime.
 *
 * Sorts a by the method of the regime the disorder falls in: below 0.2
 * sort_by_insertion, from 0.2 to below 0.5 sort_medium, from 0.5
 * sort_complex.
 */
void	sort_adaptive(t_state *state, t_disorder disorder)
{
	int	regime;

	regime = disorder_regime(disorder);
	if (regime == SIMPLE)
		sort_by_insertion(state);
	else if (regime == MEDIUM)
		sort_medium(state);
	else
		sort_complex(state);
}
