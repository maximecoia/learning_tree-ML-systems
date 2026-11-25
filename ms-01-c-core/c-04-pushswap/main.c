/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   main.c                                             :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: mcoia <mcoia@student.42.fr>                +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/23 13:56:29 by mcoia             #+#    #+#             */
/*   Updated: 2026/10/25 18:39:32 by mcoia            ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "push_swap.h"

/*
 * rank_values: the rank of each value.
 *
 * Writes in ranks[i] the rank of values[i], the number of values smaller
 * than it: 0 for the smallest, size - 1 for the largest. The values are
 * distinct. {4, 67, 3, 87, 23} gives {1, 3, 0, 4, 2};
 * {2147483647, -2147483648, 0} gives {2, 0, 1}.
 */
static void	rank_values(int *ranks, const int *values, int size)
{
	int	i;
	int	j;

	i = 0;
	while (i < size)
	{
		ranks[i] = 0;
		j = 0;
		while (j < size)
		{
			if (values[j] < values[i])
				ranks[i]++;
			j++;
		}
		i++;
	}
}

/*
 * init_state: the state of a sort.
 *
 * Receives state, whose fields hold anything, and args, as parse_args
 * filled it. Allocates the two stacks, each with room for the args->size
 * numbers, puts in a the ranks of the integers read, the first argument on
 * top, leaves b empty, every count, total_ops and output_len at 0.
 * Returns 1, or 0 when a malloc fails, with nothing of its own left
 * allocated.
 */
static int	init_state(t_state *state, const t_args *args)
{
	int	i;

	state->a.values = malloc(sizeof(int) * args->size);
	state->b.values = malloc(sizeof(int) * args->size);
	if (!state->a.values || !state->b.values)
	{
		free(state->a.values);
		free(state->b.values);
		return (0);
	}
	state->a.size = args->size;
	state->b.size = 0;
	state->total_ops = 0;
	state->output_len = 0;
	i = 0;
	while (i < OP_COUNT)
	{
		state->op_counts[i] = 0;
		i++;
	}
	rank_values(state->a.values, args->values, args->size);
	return (1);
}

/*
 * free_all: free everything.
 *
 * Frees the two stacks of state and the integers args holds: three blocks.
 */
static void	free_all(t_state *state, t_args *args)
{
	free(state->a.values);
	free(state->b.values);
	free(args->values);
}

/*
 * run_strategy: the sort the selector chooses.
 *
 * Sorts a: MEDIUM and COMPLEX by sort_medium and sort_complex, whatever
 * the size; SIMPLE, or up to five elements, by sort_simple; any other
 * selector by sort_adaptive, with the disorder.
 */
static void	run_strategy(t_state *state, int strategy, t_disorder disorder)
{
	if (strategy == MEDIUM)
		sort_medium(state);
	else if (strategy == COMPLEX)
		sort_complex(state);
	else if (strategy == SIMPLE || state->a.size <= 5)
		sort_simple(state);
	else
		sort_adaptive(state, disorder);
}

/*
 * main: the program.
 *
 * Reads the arguments. On a faulty input, or a malloc that fails, writes
 * "Error\n" on fd 2 and nothing on fd 1, and returns 1. With nothing to
 * sort, no argument or options alone, writes nothing and returns 0.
 * Otherwise measures the disorder of the integers read, sorts a unless it
 * is sorted already, writes the operations on fd 1, then the bench on fd 2
 * when --bench was given, frees everything, and returns 0.
 * ./push_swap 2 1 3 6 5 8 prints 14 operations; a sorted input prints none.
 */
int	main(int argc, char **argv)
{
	t_args		args;
	t_state		state;
	t_disorder	disorder;
	int			status;

	status = parse_args(argc, argv, &args);
	if (status == 1 && !init_state(&state, &args))
	{
		free(args.values);
		status = 0;
	}
	if (status == 0)
		write(2, "Error\n", 6);
	if (status <= 0)
		return (status == 0);
	disorder = measure_disorder(args.values, args.size);
	if (!is_sorted(&state.a))
		run_strategy(&state, args.strategy, disorder);
	flush_ops(&state);
	if (args.bench)
		print_bench(&state, disorder, args.strategy);
	free_all(&state, &args);
	return (0);
}
