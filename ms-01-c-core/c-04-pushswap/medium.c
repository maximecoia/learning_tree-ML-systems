/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   medium.c                                           :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: mcoia <mcoia@student.42.fr>                +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/23 13:56:29 by mcoia             #+#    #+#             */
/*   Updated: 2026/10/25 15:03:31 by mcoia            ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

/*
 * chunk_size_for: the width of a chunk.
 *
 * Returns the width of a chunk for size elements, about 1.5 times root,
 * root being the smallest integer whose square reaches size: 6 for 16, 15
 * for 100, 34 for 500. It grows like the square root of size.
 */
static int	chunk_size_for(int size)
{
	int	root;

	root = 1;
	while (root * root < size)
		root++;
	return (root * 3 / 2);
}

/*
 * push_chunks: a into b, chunk by chunk.
 *
 * Receives state, a holding ranks and b empty, and chunk_size, the width of
 * the window of ranks that may go to b. Sends every element of a to b; a
 * ends empty, b in bands of ranks, the large ones near its top and its
 * bottom. A top rank within pushed + chunk_size goes to b with pb, then
 * to the bottom of b with rb when it is within pushed; any other is
 * passed over with ra.
 * On 10 14 5 1 9 2 3 11 13 7 8 4 0 6 15 12 with a width of 6: 31
 * operations, 16 pb, 10 rb, 5 ra.
 */
static void	push_chunks(t_state *state, int chunk_size)
{
	int	pushed;

	pushed = 0;
	while (state->a.size > 0)
	{
		if (state->a.values[0] <= pushed + chunk_size)
		{
			apply_op(state, OP_PB);
			if (state->b.values[0] <= pushed && state->b.size > 1)
				apply_op(state, OP_RB);
			pushed++;
		}
		else
			apply_op(state, OP_RA);
	}
}

/*
 * max_position: where is the largest?
 *
 * Returns the position of the largest element of the stack, 0 for the top:
 * a position, not a value. The stack is not empty. [2 7 1] gives 1,
 * [0 1 2 3] gives 3.
 */
static int	max_position(const t_stack *stack)
{
	int	i;
	int	position_of_max;

	position_of_max = 0;
	i = 1;
	while (i < stack->size)
	{
		if (stack->values[i] > stack->values[position_of_max])
			position_of_max = i;
		i++;
	}
	return (position_of_max);
}

/*
 * push_back_to_a: b back into a, the largest first.
 *
 * Receives state, a empty and b as push_chunks leaves it. Brings every
 * element of b back on a, the largest first, each by the shorter rotation
 * of b; b ends empty and a sorted.
 */
static void	push_back_to_a(t_state *state)
{
	while (state->b.size > 0)
	{
		rotate_b_by(state, cost_to_top(max_position(&state->b), state->b.size));
		apply_op(state, OP_PA);
	}
}

/*
 * sort_medium: the medium strategy.
 *
 * Sorts a, holding ranks, and leaves b empty: push_chunks with the width
 * chunk_size_for gives for the size of a, then push_back_to_a.
 */
void	sort_medium(t_state *state)
{
	push_chunks(state, chunk_size_for(state->a.size));
	push_back_to_a(state);
}
