/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   push_swap.h                                        :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: mcoia <mcoia@student.42.fr>                +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/10/19 20:00:00 by mcoia             #+#    #+#             */
/*   Updated: 2026/10/19 20:00:00 by mcoia            ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#ifndef PUSH_SWAP_H
# define PUSH_SWAP_H

# include <stdlib.h>
# include <unistd.h>

/*
** The eleven operations, by index. The counters of the bench and the table
** of names share this order, so an operation is one small integer.
*/
# define OP_SA 0
# define OP_SB 1
# define OP_SS 2
# define OP_PA 3
# define OP_PB 4
# define OP_RA 5
# define OP_RB 6
# define OP_RR 7
# define OP_RRA 8
# define OP_RRB 9
# define OP_RRR 10
# define OP_COUNT 11

/*
** The strategy selectors. SIMPLE, MEDIUM and COMPLEX also name the three
** complexity classes, which is what the adaptive strategy picks between.
*/
# define ADAPTIVE 0
# define SIMPLE 1
# define MEDIUM 2
# define COMPLEX 3

/*
** The size of the buffer the operations are written to before they reach
** the standard output.
*/
# define OUTPUT_SIZE 4096

/*
** What the command line asks for: the integers in their order, how many
** there are, the strategy selected, and bench at 1 when --bench was given.
*/
typedef struct s_args
{
	int	*values;
	int	size;
	int	strategy;
	int	bench;
}	t_args;

/*
** A stack is an array whose index 0 is the top. size counts the elements
** in it; the array has room for every number of the input.
*/
typedef struct s_stack
{
	int	*values;
	int	size;
}	t_stack;

/*
** The whole state of a sort: both stacks, the count of each operation and
** their total, for the bench, and the buffer the operations are written to
** before they reach the standard output.
*/
typedef struct s_state
{
	t_stack	a;
	t_stack	b;
	int		op_counts[OP_COUNT];
	int		total_ops;
	char	output[OUTPUT_SIZE];
	int		output_len;
}	t_state;

/*
** Inversions over all pairs i < j, kept as two integers: the ratio is only
** formed when it is printed, so the thresholds are compared exactly.
*/
typedef struct s_disorder
{
	long	mistakes;
	long	pairs;
}	t_disorder;

int			parse_int(const char *str, int *value);
int			parse_args(int argc, char **argv, t_args *args);

void		apply_op(t_state *state, int op);

const char	*op_name(int op);
void		record_op(t_state *state, int op);
void		flush_ops(t_state *state);
void		put_str(int fd, const char *str);
void		put_nbr(int fd, long number);

int			cost_to_top(int position, int size);
int			combined_cost(int cost_a, int cost_b);
void		rotate_a_by(t_state *state, int cost);
void		rotate_b_by(t_state *state, int cost);
void		rotate_both_by(t_state *state, int cost_a, int cost_b);

int			is_sorted(const t_stack *stack);
void		sort_simple(t_state *state);
void		sort_medium(t_state *state);
void		sort_complex(t_state *state);
void		sort_adaptive(t_state *state, t_disorder disorder);

t_disorder	measure_disorder(const int *values, int size);
int			disorder_regime(t_disorder disorder);
const char	*strategy_name(int strategy);
const char	*class_name(int complexity_class);
void		print_bench(const t_state *state, t_disorder disorder,
				int strategy);

#endif
