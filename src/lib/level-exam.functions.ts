import { createServerFn } from "@tanstack/react-start";
import { z } from "zod";
import { requireSupabaseAuth } from "@/integrations/supabase/auth-middleware";
import { EXAM_PARTS } from "./level-exam";
import { levelExamState, submitLevelExamPart } from "./level-exam.server";

const levelSchema = z.union([z.literal(12), z.literal(16)]);

export const getLevelExam = createServerFn({ method: "GET" })
  .middleware([requireSupabaseAuth])
  .inputValidator((input) => z.object({ level: levelSchema }).parse(input))
  .handler(({ context, data }) => levelExamState(context.supabase, context.userId, data.level));

export const submitExamPart = createServerFn({ method: "POST" })
  .middleware([requireSupabaseAuth])
  .inputValidator((input) =>
    z.object({ level: levelSchema, part: z.enum(EXAM_PARTS), answers: z.array(z.string().max(6000)).min(1).max(12) }).parse(input),
  )
  .handler(({ context, data }) => submitLevelExamPart(context.supabase, context.userId, data));
