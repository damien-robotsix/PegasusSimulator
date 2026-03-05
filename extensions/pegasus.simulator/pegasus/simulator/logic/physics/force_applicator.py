class ForceApplicator:
    def apply_body_force(self, prim_path, force):
        raise NotImplementedError

    def apply_body_torque(self, prim_path, torque):
        raise NotImplementedError

class DynamicControlForceApplicator(ForceApplicator):
    def apply_body_force(self, prim_path, force):
        # Implementation for applying force using dynamic control
        pass

    def apply_body_torque(self, prim_path, torque):
        # Implementation for applying torque using dynamic control
        pass

class TensorForceApplicator(ForceApplicator):
    def apply_body_force(self, prim_path, force):
        # Implementation using omni.physics.tensors.RigidBodyView
        pass

    def apply_body_torque(self, prim_path, torque):
        # Implementation using omni.physics.tensors.RigidBodyView
        pass